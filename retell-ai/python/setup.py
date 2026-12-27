"""Add your Vobiz number and trunk to Retell AI. Run this once."""

import os

from common import phone_number, post, setting, sip_domain

API = os.getenv("RETELL_API_URL") or "https://api.retellai.com"
agents = [{"agent_id": setting("RETELL_AGENT_ID"), "weight": 1}]

number = post(
    f"{API}/import-phone-number",
    {"Authorization": f"Bearer {setting('RETELL_API_KEY')}"},
    {
        "phone_number": phone_number(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
        "nickname": "Vobiz",
        "termination_uri": sip_domain(),
        "transport": "TCP",
        "sip_trunk_auth_username": setting("VOBIZ_SIP_USERNAME"),
        "sip_trunk_auth_password": setting("VOBIZ_SIP_PASSWORD"),
        "outbound_agents": agents,
        "inbound_agents": agents,
    },
)
print(f"Done. {number['phone_number']} is ready in Retell AI.")
