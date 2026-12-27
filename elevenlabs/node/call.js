// Asks your ElevenLabs agent to call a phone.

import { exit, numberToCall, post, setting } from "./common.js";

const API = process.env.ELEVENLABS_API_URL || "https://api.elevenlabs.io";

const call = await post(
  `${API}/v1/convai/sip-trunk/outbound-call`,
  { "xi-api-key": setting("ELEVENLABS_API_KEY") },
  {
    agent_id: setting("ELEVENLABS_AGENT_ID"),
    agent_phone_number_id: setting("ELEVENLABS_PHONE_NUMBER_ID"),
    to_number: numberToCall(),
  },
);
if (!call.success) exit(`The call didn't go through: ${call.message}`);
console.log(`Call placed. Conversation ID: ${call.conversation_id}`);
