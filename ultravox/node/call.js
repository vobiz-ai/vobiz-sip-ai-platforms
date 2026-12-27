// Asks your Ultravox agent to call a phone.

import { numberToCall, phoneNumber, post, setting, sipDomain } from "./common.js";

const API = process.env.ULTRAVOX_API_URL || "https://api.ultravox.ai";

const call = await post(
  `${API}/api/agents/${setting("ULTRAVOX_AGENT_ID")}/calls`,
  { "X-API-Key": setting("ULTRAVOX_API_KEY") },
  {
    medium: {
      sip: {
        outgoing: {
          to: `sip:${numberToCall()}@${sipDomain()}`,
          from: phoneNumber(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
          username: setting("VOBIZ_SIP_USERNAME"),
          password: setting("VOBIZ_SIP_PASSWORD"),
        },
      },
    },
    // Wait for the person to say hello, so the agent doesn't talk while the phone is ringing.
    firstSpeakerSettings: { user: {} },
  },
);
console.log(`Call placed. Call ID: ${call.callId}`);
