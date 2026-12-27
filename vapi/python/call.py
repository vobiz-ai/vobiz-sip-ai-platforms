"""Ask your Vapi assistant to call a phone."""

import os

from common import number_to_call, post, setting

API = os.getenv("VAPI_API_URL") or "https://api.vapi.ai"

call = post(
    f"{API}/call/phone",
    {"Authorization": f"Bearer {setting('VAPI_PRIVATE_KEY')}"},
    {
        "assistantId": setting("VAPI_ASSISTANT_ID"),
        "phoneNumberId": setting("VAPI_PHONE_NUMBER_ID"),
        "customer": {"number": number_to_call()},
    },
)
print(f"Call placed. Call ID: {call['id']}, status: {call['status']}")
