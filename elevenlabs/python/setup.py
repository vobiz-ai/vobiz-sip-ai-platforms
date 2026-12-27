"""Add your Vobiz number and trunk to ElevenLabs. Run this once."""

import os

from common import phone_number, post, setting, sip_domain

API = os.getenv("ELEVENLABS_API_URL") or "https://api.elevenlabs.io"

number = post(
    f"{API}/v1/convai/phone-numbers",
    {"xi-api-key": setting("ELEVENLABS_API_KEY")},
    {
        "provider": "sip_trunk",
        "label": "Vobiz",
        "phone_number": phone_number(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
        "agent_id": setting("ELEVENLABS_AGENT_ID"),  # The agent that answers calls to this number.
        "outbound_trunk_config": {
            "address": sip_domain(),
            "transport": "tcp",
            "credentials": {
                "username": setting("VOBIZ_SIP_USERNAME"),
                "password": setting("VOBIZ_SIP_PASSWORD"),
            },
        },
    },
)
print("Done. Add this line to .env:")
print(f"ELEVENLABS_PHONE_NUMBER_ID={number['phone_number_id']}")
