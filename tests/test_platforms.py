"""Runs every script in both languages against fake platform APIs on this computer. No account is used and no call is placed."""

import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
NUMBER, PHONE, DOMAIN = "+15550000001", "+15550000002", "test-trunk.sip.vobiz.ai"
SECRETS = ("test-key", "test-password")
COMMANDS = {
    "python": lambda platform, script: [sys.executable, str(ROOT / platform / "python" / f"{script}.py")],
    "node": lambda platform, script: ["node", str(ROOT / platform / "node" / f"{script}.js")],
}
# Path -> (header the platform expects, reply). From each platform's API reference, December 2026.
BEARER, ELEVEN, ULTRAVOX = ("Authorization", "Bearer test-key"), ("xi-api-key", "test-key"), ("X-API-Key", "test-key")
ROUTES = {
    "/v1/convai/phone-numbers": (ELEVEN, {"phone_number_id": "phnum_1"}),
    "/v1/convai/sip-trunk/outbound-call": (ELEVEN, {"success": True, "message": "ok", "conversation_id": "conv_1"}),
    "/import-phone-number": (BEARER, {"phone_number": NUMBER, "phone_number_type": "custom"}),
    "/v2/create-phone-call": (BEARER, {"call_id": "call_1", "call_status": "registered"}),
    "/credential": (BEARER, {"id": "cred-1"}),
    "/phone-number": (BEARER, {"id": "phone-1"}),
    "/call/phone": (BEARER, {"id": "call-1", "status": "queued"}),
    "/api/agents/agent-1/calls": (ULTRAVOX, {"callId": "call-1"}),
}


class FakePlatform(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.seen.append((self.path, body))
        (header, value), reply = ROUTES[self.path]
        status = 200 if self.headers[header] == value else 401
        reply = {**reply, **self.server.replies.get(self.path, {})} if status == 200 else {"message": "Unauthorized"}
        self.send_response(status)
        self.end_headers()
        self.wfile.write(json.dumps(reply).encode())

    def log_message(self, *args):
        pass


@pytest.fixture
def api():
    server = ThreadingHTTPServer(("127.0.0.1", 0), FakePlatform)
    server.seen, server.replies = [], {}
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server
    server.shutdown()
    server.server_close()


@pytest.fixture(params=COMMANDS)
def language(request):
    return request.param


def run(api, language, platform, script, *args, **extra):
    url = f"http://127.0.0.1:{api.server_port}"
    settings = {
        "VOBIZ_NUMBER": NUMBER, "VOBIZ_SIP_DOMAIN": DOMAIN, "VOBIZ_SIP_USERNAME": "test-user", "VOBIZ_SIP_PASSWORD": "test-password",
        "ELEVENLABS_API_URL": url, "ELEVENLABS_API_KEY": "test-key", "ELEVENLABS_AGENT_ID": "agent-1", "ELEVENLABS_PHONE_NUMBER_ID": "phnum_1",
        "RETELL_API_URL": url, "RETELL_API_KEY": "test-key", "RETELL_AGENT_ID": "agent-1",
        "VAPI_API_URL": url, "VAPI_PRIVATE_KEY": "test-key", "VAPI_ASSISTANT_ID": "assistant-1", "VAPI_PHONE_NUMBER_ID": "phone-1",
        "ULTRAVOX_API_URL": url, "ULTRAVOX_API_KEY": "test-key", "ULTRAVOX_AGENT_ID": "agent-1",
        **extra,
    }
    result = subprocess.run(COMMANDS[language](platform, script) + list(args), env={**os.environ, **settings}, capture_output=True, text=True, timeout=30)
    assert not any(secret in result.stdout + result.stderr for secret in SECRETS)
    return result


def test_elevenlabs(api, language):
    result = run(api, language, "elevenlabs", "setup")
    assert "ELEVENLABS_PHONE_NUMBER_ID=phnum_1" in result.stdout, result.stderr
    assert "conv_1" in run(api, language, "elevenlabs", "call", PHONE).stdout
    (_, number), (_, call) = api.seen
    assert number == {
        "provider": "sip_trunk", "label": "Vobiz", "phone_number": NUMBER, "agent_id": "agent-1",
        "outbound_trunk_config": {"address": DOMAIN, "transport": "tcp", "credentials": {"username": "test-user", "password": "test-password"}},
    }
    assert call == {"agent_id": "agent-1", "agent_phone_number_id": "phnum_1", "to_number": PHONE}


def test_elevenlabs_shows_a_failed_call(api, language):
    api.replies["/v1/convai/sip-trunk/outbound-call"] = {"success": False, "message": "busy"}
    result = run(api, language, "elevenlabs", "call", PHONE)
    assert result.returncode == 1 and "busy" in result.stderr


def test_retell(api, language):
    assert "ready in Retell AI" in run(api, language, "retell-ai", "setup").stdout
    assert "call_1" in run(api, language, "retell-ai", "call", PHONE).stdout
    (path, number), (_, call) = api.seen
    agents = [{"agent_id": "agent-1", "weight": 1}]
    assert path == "/import-phone-number"
    assert number == {
        "phone_number": NUMBER, "nickname": "Vobiz", "termination_uri": DOMAIN, "transport": "TCP",
        "sip_trunk_auth_username": "test-user", "sip_trunk_auth_password": "test-password", "outbound_agents": agents, "inbound_agents": agents,
    }
    assert call == {"from_number": NUMBER, "to_number": PHONE}


def test_vapi(api, language):
    result = run(api, language, "vapi", "setup")
    assert "cred-1.sip.vapi.ai" in result.stdout and "VAPI_PHONE_NUMBER_ID=phone-1" in result.stdout, result.stderr
    assert "call-1" in run(api, language, "vapi", "call", PHONE).stdout
    (_, trunk), (_, number), (_, call) = api.seen
    calls_out, *calls_in = trunk["gateways"]
    # Vapi accepts a host name only for calls out. Calls in need IP addresses.
    assert calls_out == {"ip": DOMAIN, "port": 5060, "outboundEnabled": True, "inboundEnabled": False}
    assert len(calls_in) == 10
    assert all(g["inboundEnabled"] and not g["outboundEnabled"] and g["ip"].replace(".", "").isdigit() for g in calls_in)
    assert trunk["outboundAuthenticationPlan"] == {"authUsername": "test-user", "authPassword": "test-password"}
    assert (number["number"], number["credentialId"], number["assistantId"]) == (NUMBER, "cred-1", "assistant-1")
    assert call == {"assistantId": "assistant-1", "phoneNumberId": "phone-1", "customer": {"number": PHONE}}


def test_ultravox(api, language):
    assert "call-1" in run(api, language, "ultravox", "call", PHONE).stdout
    ((_, call),) = api.seen
    assert call["medium"]["sip"]["outgoing"] == {"to": f"sip:{PHONE}@{DOMAIN}", "from": NUMBER, "username": "test-user", "password": "test-password"}
    assert call["firstSpeakerSettings"] == {"user": {}}


@pytest.mark.parametrize("platform", ["elevenlabs", "retell-ai", "vapi", "ultravox"])
def test_mistakes_are_explained_and_nothing_is_sent(api, language, platform):
    assert "Usage:" in run(api, language, platform, "call").stderr
    assert "The number to call should be" in run(api, language, platform, "call", "+91YYYYYYYYYY").stderr
    first = "call" if platform == "ultravox" else "setup"
    args = [PHONE] if platform == "ultravox" else []
    assert "VOBIZ_SIP_DOMAIN should look like" in run(api, language, platform, first, *args, VOBIZ_SIP_DOMAIN="sip.vobiz.ai").stderr
    assert "Set VOBIZ_SIP_PASSWORD" in run(api, language, platform, first, *args, VOBIZ_SIP_PASSWORD="YOUR_SIP_PASSWORD").stderr
    assert "VOBIZ_NUMBER should be" in run(api, language, platform, first, *args, VOBIZ_NUMBER="+91XXXXXXXXXX").stderr
    assert api.seen == []


def test_a_wrong_api_key_is_explained(api, language):
    result = run(api, language, "vapi", "call", PHONE, VAPI_PRIVATE_KEY="another")
    assert result.returncode == 1 and "returned 401" in result.stderr


@pytest.mark.parametrize("file", ["python/common.py", "node/common.js"])
def test_shared_file_is_the_same_in_every_folder(file):
    assert len({(ROOT / p / file).read_text() for p in ("elevenlabs", "retell-ai", "vapi", "ultravox")}) == 1
