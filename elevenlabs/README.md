# ElevenLabs on your Vobiz number

Give your ElevenLabs agent a Vobiz phone number, so it can make and answer phone calls.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/how-it-works-dark.svg">
  <img src="./assets/how-it-works-light.svg" alt="Your app asks the ElevenLabs API to start a call. ElevenLabs sends it to your Vobiz trunk, which places it on the phone network.">
</picture>

## Before you start

- Python 3.9 or newer, or Node.js 20.12 or newer.
- A Vobiz account with a phone number, enough balance for a test call, and an [outbound trunk](https://www.vobiz.ai/docs/platform/sip/outbound-trunks) with a username and password.
- An [ElevenLabs](https://elevenlabs.io) agent, and an API key that can write **ElevenLabs Agents**.

> [!WARNING]
> `call` places a real call. Vobiz bills it, and ElevenLabs may charge for it too.

## Run it

### 1. Clone the repo

```bash
git clone https://github.com/vobiz-ai/vobiz-sip-ai-platforms.git
cd vobiz-sip-ai-platforms/elevenlabs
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

### 4. Connect your number to ElevenLabs

Run this once.

Python:

```bash
python setup.py
```

Node.js:

```bash
node setup.js
```

It adds your Vobiz number and trunk to ElevenLabs, then prints a line that starts with `ELEVENLABS_PHONE_NUMBER_ID`. Add that line to `.env`.

### 5. Test it: make a call

Put your own phone number after the command, with `+` and the country code.

Python:

```bash
python call.py +91YYYYYYYYYY
```

Node.js:

```bash
node call.js +91YYYYYYYYYY
```

Your phone rings, and the agent speaks when you answer. The script waits for the answer, then prints the conversation ID.

### 6. Answer calls (optional)

When someone calls your Vobiz number, the agent can answer. In the [Vobiz Console](https://console.vobiz.ai):

1. Go to **SIP Trunks** > **Inbound Trunks** > **Origination URI** and click **+ Add Origination URI**. Enter `sip.rtc.elevenlabs.io:5060`, without `sip:` in front, and choose **TCP**.
2. Go to **SIP Trunks** > **Inbound Trunks** and click **+ Create New Trunk**. Choose that URI as the **Primary URI**, then click **Create Trunk**.
3. Open the trunk, go to **Linked Numbers**, click **Link Numbers** and choose your number. If it's attached to a voice application, detach it first.

Then call your Vobiz number from any phone.

## Configuration

| Variable | Required | Default | Description |
|---|---|---|---|
| `VOBIZ_SIP_DOMAIN` | Yes | | Your outbound trunk's SIP domain, such as `abc123.sip.vobiz.ai`. |
| `VOBIZ_SIP_USERNAME` | Yes | | The username of your SIP credential. |
| `VOBIZ_SIP_PASSWORD` | Yes | | Its password. |
| `VOBIZ_NUMBER` | Yes | | Your Vobiz number, with `+` and the country code. People you call see this number. |
| `ELEVENLABS_API_KEY` | Yes | | Your ElevenLabs API key. |
| `ELEVENLABS_AGENT_ID` | Yes | | The agent that makes and answers the calls. |
| `ELEVENLABS_PHONE_NUMBER_ID` | To call | | Printed by the setup script. |
| `ELEVENLABS_API_URL` | No | `https://api.elevenlabs.io` | Change it only if your account is in another ElevenLabs region. |

## Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `401` | The API key is wrong or can't write agents | Check the key and its permissions in ElevenLabs. |
| The call connects, but the agent is silent | The agent has no first message or voice | Set both in ElevenLabs. |
| Vobiz rejects the call | The SIP username or password is wrong, or `VOBIZ_NUMBER` isn't on your account | Correct them in `.env` and update the number in ElevenLabs. |
| The call ends with a balance error | Your Vobiz balance is too low | Add funds in the console. |

## Before you go to production

- **Call only people who agreed to it,** and follow the rules for automated calls in their country.
- **Keep your keys and SIP password on your server.** Never put them in an app, a web page or Git.
- **Run the setup script only once.** Running it again tries to add the same number twice.

## Learn more

- [ElevenLabs: SIP trunking](https://elevenlabs.io/docs/conversational-ai/phone-numbers/sip-trunking)
- [SIP trunking on Vobiz](https://www.vobiz.ai/docs/concepts/sip-trunking)
