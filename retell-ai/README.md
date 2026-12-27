# Retell AI on your Vobiz number

Give your Retell AI agent a Vobiz phone number, so it can make and answer phone calls.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/how-it-works-dark.svg">
  <img src="./assets/how-it-works-light.svg" alt="Calls go both ways between the phone network, your Vobiz trunks and your Retell AI agent.">
</picture>

## Before you start

- Python 3.9 or newer, or Node.js 20.12 or newer.
- A Vobiz account with a phone number, enough balance for a test call, and an [outbound trunk](https://www.vobiz.ai/docs/platform/sip/outbound-trunks) with a username and password.
- A [Retell AI](https://dashboard.retellai.com) account with a published agent and an API key.

> [!WARNING]
> `call` places a real call. Vobiz bills it, and Retell AI may charge for it too.

## Run it

### 1. Clone the repo

```bash
git clone https://github.com/vobiz-ai/vobiz-sip-ai-platforms.git
cd vobiz-sip-ai-platforms/retell-ai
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

### 4. Connect your number to Retell AI

Run this once.

Python:

```bash
python setup.py
```

Node.js:

```bash
node setup.js
```

It adds your Vobiz number and trunk to Retell AI, and sets your agent for calls in both directions.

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

Your phone rings, and the agent speaks when you answer. The script prints the call ID.

### 6. Answer calls (optional)

When someone calls your Vobiz number, the agent can answer. In the [Vobiz Console](https://console.vobiz.ai):

1. Go to **SIP Trunks** > **Inbound Trunks** > **Origination URI** and click **+ Add Origination URI**. Enter `sip.retellai.com`, without `sip:` in front, and choose **TCP**.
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
| `RETELL_API_KEY` | Yes | | Your Retell AI API key. |
| `RETELL_AGENT_ID` | Yes | | The agent that makes and answers the calls. |

## Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `401` | The API key is wrong | Copy it again from Retell AI. |
| The call fails with an error about the agent | The number has no agent, or the agent isn't published | Check the number and the agent in Retell AI. |
| Vobiz rejects the call | The SIP username or password is wrong, or `VOBIZ_NUMBER` isn't on your account | Correct them in `.env` and update the number in Retell AI. |
| The call ends with a balance error | Your Vobiz balance is too low | Add funds in the console. |

## Before you go to production

- **Call only people who agreed to it,** and follow the rules for automated calls in their country.
- **Keep your keys and SIP password on your server.** Never put them in an app, a web page or Git.
- **Run the setup script only once.** Running it again tries to add the same number twice.

## Learn more

- [Retell AI: custom telephony](https://docs.retellai.com/deploy/custom-telephony)
- [SIP trunking on Vobiz](https://www.vobiz.ai/docs/concepts/sip-trunking)
