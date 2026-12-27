# Ultravox on your Vobiz number

Give your Ultravox agent a Vobiz phone number, so it can make phone calls.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/how-it-works-dark.svg">
  <img src="./assets/how-it-works-light.svg" alt="Your app asks Ultravox to start a call. Ultravox sends it to your Vobiz trunk, which places it on the phone network.">
</picture>

## Before you start

- Python 3.9 or newer, or Node.js 20.12 or newer.
- A Vobiz account with a phone number, enough balance for a test call, and an [outbound trunk](https://www.vobiz.ai/docs/platform/sip/outbound-trunks) with a username and password.
- An [Ultravox](https://app.ultravox.ai) account with an agent and an API key.

> [!WARNING]
> `call` places a real call. Vobiz bills it, and Ultravox may charge for it too.

## Run it

### 1. Clone the repo

```bash
git clone https://github.com/vobiz-ai/vobiz-sip-ai-platforms.git
cd vobiz-sip-ai-platforms/ultravox
```

### 2. Configure

```bash
cp .env.example .env
```

Fill in `.env` with the values under [Configuration](#configuration).

### 3. Install the dependencies

Python:

```bash
cd python
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Node.js has nothing to install:

```bash
cd node
```

### 4. Test it: make a call

Put your own phone number after the command, with `+` and the country code.

Python:

```bash
python call.py +91YYYYYYYYYY
```

Node.js:

```bash
node call.js +91YYYYYYYYYY
```

Your phone rings. Answer it and say hello, because the agent waits for you to speak first. The script prints the call ID.

## Configuration

| Variable | Required | Default | Description |
|---|---|---|---|
| `VOBIZ_SIP_DOMAIN` | Yes | | Your outbound trunk's SIP domain, such as `abc123.sip.vobiz.ai`. |
| `VOBIZ_SIP_USERNAME` | Yes | | The username of your SIP credential. |
| `VOBIZ_SIP_PASSWORD` | Yes | | Its password. |
| `VOBIZ_NUMBER` | Yes | | Your Vobiz number, with `+` and the country code. People you call see this number. |
| `ULTRAVOX_API_KEY` | Yes | | Your Ultravox API key. |
| `ULTRAVOX_AGENT_ID` | Yes | | The agent that makes the calls. |

## Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `401` or `403` from Ultravox | The API key is wrong | Copy it again from Ultravox. |
| You answer and hear nothing | The agent waits for you to speak first | Say hello. |
| The phone doesn't ring | Vobiz refused the call | Look at the SIP log for the call in Ultravox. |
| Vobiz rejects the call | The SIP username or password is wrong, or `VOBIZ_NUMBER` isn't on your account | Correct them in `.env`. |
| The call ends with a balance error | Your Vobiz balance is too low | Add funds in the console. |

## Before you go to production

- **Call only people who agreed to it,** and follow the rules for automated calls in their country.
- **Keep your keys and SIP password on your server.** Never put them in an app, a web page or Git.

## Learn more

- [Ultravox: SIP](https://docs.ultravox.ai/telephony/sip)
- [SIP trunking on Vobiz](https://www.vobiz.ai/docs/concepts/sip-trunking)
