// Adds your Vobiz trunk and number to Vapi. Run this once.

import { phoneNumber, post, setting, sipDomain } from "./common.js";

const API = process.env.VAPI_API_URL || "https://api.vapi.ai";
const HEADERS = { Authorization: `Bearer ${setting("VAPI_PRIVATE_KEY")}` };

// Vobiz sends calls to Vapi from these addresses. They can change, so check the list:
// https://www.vobiz.ai/docs/concepts/ip-whitelisting
const VOBIZ_IPS = [
  "13.203.7.132", "65.2.100.211", "13.126.98.234", "13.235.11.131", "13.233.44.61",
  "3.111.255.163", "3.111.128.110", "43.204.64.203", "15.207.232.91", "35.154.133.28",
];

const number = phoneNumber(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER");
const assistantId = setting("VAPI_ASSISTANT_ID");

const callsOut = { ip: sipDomain(), port: 5060, outboundEnabled: true, inboundEnabled: false };
const callsIn = VOBIZ_IPS.map((ip) => ({ ip, port: 5060, netmask: 32, outboundEnabled: false, inboundEnabled: true }));
const trunk = await post(`${API}/credential`, HEADERS, {
  provider: "byo-sip-trunk",
  name: "Vobiz",
  gateways: [callsOut, ...callsIn],
  outboundLeadingPlusEnabled: true,
  outboundAuthenticationPlan: {
    authUsername: setting("VOBIZ_SIP_USERNAME"),
    authPassword: setting("VOBIZ_SIP_PASSWORD"),
  },
});
console.log(`Trunk added. For calls in, send them to: ${trunk.id}.sip.vapi.ai`);

const phone = await post(`${API}/phone-number`, HEADERS, {
  provider: "byo-phone-number",
  name: "Vobiz",
  number,
  credentialId: trunk.id,
  assistantId, // The assistant that answers calls to this number.
});
console.log("Done. Add this line to .env:");
console.log(`VAPI_PHONE_NUMBER_ID=${phone.id}`);
