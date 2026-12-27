"""Ask your Retell AI agent to call a phone."""

import os

from common import number_to_call, phone_number, post, setting

API = os.getenv("RETELL_API_URL") or "https://api.retellai.com"

call = post(
    f"{API}/v2/create-phone-call",
    {"Authorization": f"Bearer {setting('RETELL_API_KEY')}"},
    {
        "from_number": phone_number(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
        "to_number": number_to_call(),
    },
)
print(f"Call placed. Call ID: {call['call_id']}, status: {call['call_status']}")
