// Adds your Vobiz number and trunk to Retell AI. Run this once.

import { phoneNumber, post, setting, sipDomain } from "./common.js";

const API = process.env.RETELL_API_URL || "https://api.retellai.com";
const agents = [{ agent_id: setting("RETELL_AGENT_ID"), weight: 1 }];

const number = await post(
  `${API}/import-phone-number`,
  { Authorization: `Bearer ${setting("RETELL_API_KEY")}` },
  {
    phone_number: phoneNumber(setting("VOBIZ_NUMBER"), "VOBIZ_NUMBER"),
    nickname: "Vobiz",
    termination_uri: sipDomain(),
    transport: "TCP",
    sip_trunk_auth_username: setting("VOBIZ_SIP_USERNAME"),
    sip_trunk_auth_password: setting("VOBIZ_SIP_PASSWORD"),
    outbound_agents: agents,
    inbound_agents: agents,
  },
);
console.log(`Done. ${number.phone_number} is ready in Retell AI.`);
