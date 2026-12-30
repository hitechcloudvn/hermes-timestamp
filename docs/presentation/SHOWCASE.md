<p align="center"><img src="images/banner-en.png" alt="Hermes Timestamp"></p>

# Hermes Timestamp: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Puts the date and time in front of every user message in Hermes Agent.

Download: [PowerPoint](hermes-timestamp-en.pptx) · [PDF](hermes-timestamp-en.pdf)

## What a time stamp changes

| Before | With this project |
| --- | --- |
| The model sees messages without knowing when they came | Each user message starts with its date and time |
| "What did I ask at three yesterday?" is hard to search | Search the history for a time such as 15:00 |
| Editing every client to send the time is not practical | One hook in the gateway covers every channel |

## Small on purpose

<img src="images/features-en.png" alt="Stamps user messages; Searchable history; Commands untouched; Bot messages untouched">

## One hook, four steps

<img src="images/flow-en.png" alt="Message arrives → Filter → Rewrite → Store">

## All the files that matter

| Part | What it does |
| --- | --- |
| __init__.py | The hook and register(ctx), about 40 lines |
| plugin.yaml | Name, version and the hook it provides |
| .github/workflows/ | CI and releases |

## Install in three steps

1. Clone the repository into ~/.hermes/plugins
2. Add hermes-timestamp to plugins.enabled in config.yaml
3. Restart the gateway and send a message

```bash
git clone https://github.com/hitechcloudvn/hermes-timestamp.git \
  ~/.hermes/plugins/hermes-timestamp

# config.yaml
#   plugins:
#     enabled:
#       - hermes-timestamp
# then restart the Hermes gateway
```

## Know the limits

- **Server local time.** The stamp uses the clock and time zone of the gateway host; there is no time zone setting
- **Fixed format.** The format is written in the code and has no year
- **Gateway only.** It works on messages that pass through the Hermes gateway
- **No automated tests.** The repository has no test suite yet

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hermes-timestamp-en.pdf)
