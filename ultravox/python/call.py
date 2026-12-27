"""Ask your Ultravox agent to call a phone."""

import os

from common import number_to_call, phone_number, post, setting, sip_domain

API = os.getenv("ULTRAVOX_API_URL") or "https://api.ultravox.ai"

call = post(
    f"{API}/api/agents/{setting('ULTRAVOX_AGENT_ID')}/calls",
    {"X-API-Key": setting("ULTRAVOX_API_KEY")},
    {
        "medium": {
            "sip": {
                "outgoing": {
                    "to": f"sip:{number_to_call()}@{sip_domain()}",
                    "from": phone_number(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
                    "username": setting("VOBIZ_SIP_USERNAME"),
                    "password": setting("VOBIZ_SIP_PASSWORD"),
                }
            }
        },
        # Wait for the person to say hello, so the agent doesn't talk while the phone is ringing.
        "firstSpeakerSettings": {"user": {}},
    },
)
print(f"Call placed. Call ID: {call['callId']}")
