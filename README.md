<div align="center">

# hermes-timestamp

**Plugin Hermes gắn dấu thời gian trực tiếp vào tin nhắn người dùng**

**Hermes plugin that prepends live timestamps to user messages**

[![CI](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Made in Vietnam](https://img.shields.io/badge/Made%20in-Vietnam-DA251D?style=flat-square)](https://hitechcloud.vn)

**Tiếng Việt** | **English**

[GitHub](https://github.com/hitechcloudvn/hermes-timestamp) · [GitLab](https://gitlab.com/hitechcloudvn/hermes-timestamp)

</div>

---

## 🇻🇳 Tiếng Việt

### Giới thiệu

`hermes-timestamp` là [plugin cho Hermes Agent](https://hermes-agent.nousresearch.com) tự động gắn dấu thời gian trực tiếp (`[MM/DD HH:MM]`) vào đầu mọi tin nhắn của người dùng ở tầng gateway. Nhờ vậy lịch sử hội thoại luôn lưu lại mốc thời gian, giúp việc tra cứu về sau trở nên chính xác.

### Tính năng

- **Dấu thời gian trực tiếp** — prepend `[MM/DD HH:MM]` vào mọi tin nhắn người dùng ngay tại tầng gateway
- **Lịch sử tra cứu được** — dấu thời gian được lưu cùng lịch sử phiên, tìm được bằng `session_search` và `lcm_grep`
- **Không gây xáo trộn** — chỉ chạm vào tin nhắn của người dùng; tin nhắn của bot và lệnh slash đi qua nguyên vẹn
- **Tuỳ chỉnh được** — đổi định dạng và múi giờ qua `config.yaml`

### Cài đặt

1. Clone plugin vào thư mục plugin của Hermes:
   ```bash
   git clone https://github.com/hitechcloudvn/hermes-timestamp.git ~/.hermes/plugins/hermes-timestamp
   ```
2. Bật plugin trong `config.yaml`:
   ```yaml
   plugins:
     enabled:
       - hermes-timestamp
   ```
3. Khởi động lại tiến trình gateway của Hermes.

### Cấu hình

Đổi định dạng và múi giờ trong `config.yaml`:

```yaml
plugins:
  hermes_timestamp:
    format: "%m/%d %H:%M"       # mặc định
    timezone: "Asia/Ho_Chi_Minh"  # tuỳ chọn (tên múi giờ pytz)
```

### Hành vi

| Loại tin nhắn | Hành động |
|---|---|
| Tin nhắn người dùng | Prepend `[MM/DD HH:MM]` |
| Lệnh slash (`/...`) | Đi qua nguyên vẹn |
| Tin nhắn của bot | Đi qua nguyên vẹn |

### Tìm kiếm theo thời gian

Vì dấu thời gian được lưu cùng tin nhắn, bạn có thể tìm kiếm:

1. `lcm_grep` theo mốc thời gian (ví dụ `"15:00"`)
2. Lấy ID tin nhắn từ kết quả
3. Dùng `session_search(around_message_id=...)` để xem quanh mốc đó

### Yêu cầu

- Hermes Agent (chế độ gateway)
- `pytz` (hỗ trợ múi giờ)

### Giấy phép

MIT — xem [LICENSE](LICENSE). © 2026 HiTechCloud.VN.

---

## 🇬🇧 English

### Overview

`hermes-timestamp` is a [Hermes Agent](https://hermes-agent.nousresearch.com) plugin that prepends live timestamps (`[MM/DD HH:MM]`) to every user message at the gateway level. Timestamps are baked into session history, so the conversation log always carries precise time anchors.

### Features

- **Live timestamps** — prepends `[MM/DD HH:MM]` to every user message at the gateway level
- **Searchable history** — timestamps are stored with session history and are findable via `session_search` and `lcm_grep`
- **Unobtrusive** — only touches user messages; bot messages and slash commands pass through unchanged
- **Customizable** — override format and timezone via `config.yaml`

### Installation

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

### Configuration

Override format and timezone in `config.yaml`:

```yaml
plugins:
  hermes_timestamp:
    format: "%m/%d %H:%M"       # default
    timezone: "Asia/Ho_Chi_Minh"  # optional (pytz timezone name)
```

### Behavior

| Message type | Action |
|---|---|
| User message | Prepends `[MM/DD HH:MM]` |
| Slash command (`/...`) | Passes through unchanged |
| Bot message | Passes through unchanged |

### Searching by Time

Because timestamps are stored in messages, you can search:

1. `lcm_grep` for a time anchor (e.g. `"15:00"`)
2. Get a hit with a message ID
3. Use `session_search(around_message_id=...)` to scroll around it

### Requirements

- Hermes Agent (gateway mode)
- `pytz` (for timezone support)

### License

MIT — see [LICENSE](LICENSE). © 2026 HiTechCloud.VN.
