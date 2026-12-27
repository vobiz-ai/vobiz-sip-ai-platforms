// Asks your Vapi assistant to call a phone.

import { numberToCall, post, setting } from "./common.js";

const API = process.env.VAPI_API_URL || "https://api.vapi.ai";

const call = await post(
  `${API}/call/phone`,
  { Authorization: `Bearer ${setting("VAPI_PRIVATE_KEY")}` },
  {
    assistantId: setting("VAPI_ASSISTANT_ID"),
    phoneNumberId: setting("VAPI_PHONE_NUMBER_ID"),
    customer: { number: numberToCall() },
  },
);
console.log(`Call placed. Call ID: ${call.id}, status: ${call.status}`);
