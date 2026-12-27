// Shared by the scripts: settings and requests.

import { existsSync } from "node:fs";
import { fileURLToPath } from "node:url";

const envFile = fileURLToPath(new URL("../.env", import.meta.url));
if (existsSync(envFile)) process.loadEnvFile(envFile);

export function exit(message) {
  console.error(message);
  process.exit(1);
}

export function setting(name) {
  const value = process.env[name] ?? "";
  if (!value || value.startsWith("YOUR_")) exit(`Set ${name} in .env.`);
  return value;
}

export function phoneNumber(value, name) {
  if (!/^\+[1-9]\d{6,14}$/.test(value)) exit(`${name} should be a full number with + and country code.`);
  return value;
}

export function sipDomain() {
  const value = setting("VOBIZ_SIP_DOMAIN");
  if (!/^[A-Za-z0-9-]+\.sip\.vobiz\.ai$/.test(value)) exit("VOBIZ_SIP_DOMAIN should look like abc123.sip.vobiz.ai.");
  return value;
}

export function numberToCall() {
  if (process.argv.length !== 3) exit("Usage: node call.js +91YYYYYYYYYY");
  return phoneNumber(process.argv[2], "The number to call");
}

export async function post(url, headers, body) {
  let response;
  try {
    response = await fetch(url, {
      method: "POST",
      headers: { ...headers, "Content-Type": "application/json" },
      body: JSON.stringify(body),
      signal: AbortSignal.timeout(120_000),
    });
  } catch (error) {
    exit(`No answer from ${url} (${error.name}). Check your dashboard before you try again.`);
  }
  const text = await response.text();
  if (!response.ok) exit(`${url} returned ${response.status}: ${text.slice(0, 500)}`);
  return JSON.parse(text);
}
