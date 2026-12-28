# AI agent platforms on Vobiz

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Node.js 20.12+](https://img.shields.io/badge/Node.js-20.12%2B-5FA04E.svg)](https://nodejs.org/)
[![Vobiz docs](https://img.shields.io/badge/Vobiz-docs-E83C00.svg)](https://www.vobiz.ai/docs/concepts/sip-trunking)

Connect the AI agent you already built to a Vobiz phone number. Each folder is one platform, in Python and Node.js, and works on its own.

| Platform | Makes calls | Answers calls | Code |
|---|---|---|---|
| [ElevenLabs](./elevenlabs) | Yes | Yes | [Python](./elevenlabs/python) · [Node.js](./elevenlabs/node) |
| [Retell AI](./retell-ai) | Yes | Yes | [Python](./retell-ai/python) · [Node.js](./retell-ai/node) |
| [Vapi](./vapi) | Yes | Yes | [Python](./vapi/python) · [Node.js](./vapi/node) |
| [Ultravox](./ultravox) | Yes | Not in this example | [Python](./ultravox/python) · [Node.js](./ultravox/node) |

**Built with:** Vobiz SIP trunks, each platform's REST API, Python, Node.js

## How it works

A SIP trunk is a phone line over the internet. Your platform sends calls to your Vobiz trunk, and Vobiz connects them to the phone network.

1. The `setup` script adds your Vobiz number and trunk to the platform. Ultravox doesn't need this step.
2. The `call` script asks the platform to call someone.
3. The platform sends the call to Vobiz, and Vobiz rings the phone.
4. The person answers and talks to your agent. They see your Vobiz number.

## Get started

```bash
git clone https://github.com/vobiz-ai/vobiz-sip-ai-platforms.git
cd vobiz-sip-ai-platforms
```

Open the folder of your platform and follow its README. You need a Vobiz account with a phone number and an [outbound trunk](https://www.vobiz.ai/docs/platform/sip/outbound-trunks).

Building your own agent instead? See the LiveKit examples for [calls in](https://github.com/vobiz-ai/vobiz-livekit-inbound) and [calls out](https://github.com/vobiz-ai/vobiz-livekit-outbound), or the [Pipecat example](https://github.com/vobiz-ai/vobiz-pipecat-agent).

## Run the tests

The tests run every script in both languages against fake platform APIs on your computer. They need no account and place no calls.

```bash
pip install -r tests/requirements.txt
pytest
```

## Support

- **A problem with an example:** [open an issue](https://github.com/vobiz-ai/vobiz-sip-ai-platforms/issues).
- **Your Vobiz account, your trunks or a live call:** in the [Vobiz Console](https://console.vobiz.ai), click **Support** > **Submit a Ticket**. Include the call UUID and the time of the call. Never share your SIP password or Auth Token.
- **Your agent or its settings:** ask the platform's own support team.
- **Platform status:** [status.vobiz.ai](https://status.vobiz.ai)

## License

[MIT](./LICENSE) © Vobiz
