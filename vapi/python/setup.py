"""Add your Vobiz trunk and number to Vapi. Run this once."""

import os

from common import phone_number, post, setting, sip_domain

API = os.getenv("VAPI_API_URL") or "https://api.vapi.ai"
HEADERS = {"Authorization": f"Bearer {setting('VAPI_PRIVATE_KEY')}"}

# Vobiz sends calls to Vapi from these addresses. They can change, so check the list:
# https://www.vobiz.ai/docs/concepts/ip-whitelisting
VOBIZ_IPS = [
    "13.203.7.132", "65.2.100.211", "13.126.98.234", "13.235.11.131", "13.233.44.61",
    "3.111.255.163", "3.111.128.110", "43.204.64.203", "15.207.232.91", "35.154.133.28",
]

number = phone_number(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER")
assistant_id = setting("VAPI_ASSISTANT_ID")

calls_out = {"ip": sip_domain(), "port": 5060, "outboundEnabled": True, "inboundEnabled": False}
calls_in = [{"ip": ip, "port": 5060, "netmask": 32, "outboundEnabled": False, "inboundEnabled": True} for ip in VOBIZ_IPS]
trunk = post(f"{API}/credential", HEADERS, {
    "provider": "byo-sip-trunk",
    "name": "Vobiz",
    "gateways": [calls_out, *calls_in],
    "outboundLeadingPlusEnabled": True,
    "outboundAuthenticationPlan": {
        "authUsername": setting("VOBIZ_SIP_USERNAME"),
        "authPassword": setting("VOBIZ_SIP_PASSWORD"),
    },
})
print(f"Trunk added. For calls in, send them to: {trunk['id']}.sip.vapi.ai")

phone = post(f"{API}/phone-number", HEADERS, {
    "provider": "byo-phone-number",
    "name": "Vobiz",
    "number": number,
    "credentialId": trunk["id"],
    "assistantId": assistant_id,  # The assistant that answers calls to this number.
})
print("Done. Add this line to .env:")
print(f"VAPI_PHONE_NUMBER_ID={phone['id']}")
