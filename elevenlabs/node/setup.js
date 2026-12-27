// Adds your Vobiz number and trunk to ElevenLabs. Run this once.

import { phoneNumber, post, setting, sipDomain } from "./common.js";

const API = process.env.ELEVENLABS_API_URL || "https://api.elevenlabs.io";

const number = await post(
  `${API}/v1/convai/phone-numbers`,
  { "xi-api-key": setting("ELEVENLABS_API_KEY") },
  {
    provider: "sip_trunk",
    label: "Vobiz",
    phone_number: phoneNumber(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
    agent_id: setting("ELEVENLABS_AGENT_ID"), // The agent that answers calls to this number.
    outbound_trunk_config: {
      address: sipDomain(),
      transport: "tcp",
      credentials: {
        username: setting("VOBIZ_SIP_USERNAME"),
        password: setting("VOBIZ_SIP_PASSWORD"),
      },
    },
  },
);
console.log("Done. Add this line to .env:");
console.log(`ELEVENLABS_PHONE_NUMBER_ID=${number.phone_number_id}`);
