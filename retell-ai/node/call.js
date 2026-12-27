// Asks your Retell AI agent to call a phone.

import { numberToCall, phoneNumber, post, setting } from "./common.js";

const API = process.env.RETELL_API_URL || "https://api.retellai.com";

const call = await post(
  `${API}/v2/create-phone-call`,
  { Authorization: `Bearer ${setting("RETELL_API_KEY")}` },
  {
    from_number: phoneNumber(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
    to_number: numberToCall(),
  },
);
console.log(`Call placed. Call ID: ${call.call_id}, status: ${call.call_status}`);
