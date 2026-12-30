<p align="center"><img src="docs/presentation/images/banner-en.png" alt="Hermes Timestamp: Puts the date and time in front of every user message in Hermes Agent"></p>

# Hermes Timestamp

**English** · [Tiếng Việt](README.vi.md)

A small [Hermes Agent](https://hermes-agent.nousresearch.com) plugin. When a user message reaches the gateway, it adds `[MM/DD HH:MM]` at the start, so the model and the stored history both know when the message was sent. It has no dependencies and no settings.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hermes-timestamp-en.pptx), [PDF](docs/presentation/hermes-timestamp-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="Small on purpose: Stamps user messages; Searchable history; Commands untouched; Bot messages untouched"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Message arrives → Filter → Rewrite → Store"></p>

## Installation

1. Clone the plugin into your Hermes plugins directory:
   ```bash
   git clone https://github.com/hitechcloudvn/hermes-timestamp.git ~/.hermes/plugins/hermes-timestamp
   ```
2. Enable this plugin by adding it to your `config.yaml`:
   ```yaml
   plugins:
     enabled:
       - hermes-timestamp
   ```
3. Restart your Hermes gateway process.

## Behaviour

| Message | What happens |
|---|---|
| Text from a user | `[MM/DD HH:MM]`, a blank line, then the original text |
| Slash command (`/...`) | Unchanged |
| Message from a bot | Unchanged |
| Empty text | Unchanged |

The time is the local time of the machine that runs the gateway. To change it, set the time zone of that machine or container (for example with the `TZ` variable).

> Earlier versions of this README described `format` and `timezone` settings. The current code does not read them; the format is fixed.

## Searching by time

Because timestamps are stored in messages, you can search:

1. `lcm_grep` for a time anchor (e.g. `"15:00"`)
2. Get a hit with a message ID
3. Use `session_search(around_message_id=...)` to scroll around it

## Requirements

Hermes Agent running in gateway mode. No other packages.

## License

MIT, see [LICENSE](LICENSE). © 2026 HiTechCloud.VN.

## Repositories

[![CI](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- GitHub: <https://github.com/hitechcloudvn/hermes-timestamp>
- GitLab: <https://gitlab.com/hitechcloudvn/hermes-timestamp>

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md)
