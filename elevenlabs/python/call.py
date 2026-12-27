"""Ask your ElevenLabs agent to call a phone."""

import os
import sys

from common import number_to_call, post, setting

API = os.getenv("ELEVENLABS_API_URL") or "https://api.elevenlabs.io"

call = post(
    f"{API}/v1/convai/sip-trunk/outbound-call",
    {"xi-api-key": setting("ELEVENLABS_API_KEY")},
    {
        "agent_id": setting("ELEVENLABS_AGENT_ID"),
        "agent_phone_number_id": setting("ELEVENLABS_PHONE_NUMBER_ID"),
        "to_number": number_to_call(),
    },
)
if not call["success"]:
    sys.exit(f"The call didn't go through: {call['message']}")
print(f"Call placed. Conversation ID: {call.get('conversation_id')}")
