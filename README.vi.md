<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="Hermes Timestamp: Gắn ngày giờ vào đầu mỗi tin nhắn người dùng trong Hermes Agent"></p>

# Hermes Timestamp

[English](README.md) · **Tiếng Việt**

Plugin nhỏ cho [Hermes Agent](https://hermes-agent.nousresearch.com). Khi tin nhắn người dùng tới gateway, plugin thêm `[MM/DD HH:MM]` vào đầu, nhờ đó cả mô hình lẫn lịch sử lưu trữ đều biết tin được gửi lúc nào. Plugin không cần thư viện ngoài và không có thiết lập.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hermes-timestamp-vi.pptx), [PDF](docs/presentation/hermes-timestamp-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Cố ý làm gọn: Đóng dấu tin người dùng; Tìm lại được; Không đụng tới lệnh; Không đụng tới tin của bot"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Tin nhắn đến → Lọc → Viết lại → Lưu"></p>

## Cài đặt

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

## Cách hoạt động chi tiết

| Tin nhắn | Kết quả |
|---|---|
| Nội dung từ người dùng | `[MM/DD HH:MM]`, một dòng trống, rồi tới nội dung gốc |
| Lệnh slash (`/...`) | Giữ nguyên |
| Tin nhắn của bot | Giữ nguyên |
| Nội dung rỗng | Giữ nguyên |

Giờ được lấy theo giờ địa phương của máy chạy gateway. Muốn đổi, hãy đặt múi giờ cho máy hoặc container đó (ví dụ bằng biến `TZ`).

> README trước đây có nói tới thiết lập `format` và `timezone`. Mã nguồn hiện tại không đọc hai thiết lập này, định dạng là cố định.

## Tìm kiếm theo thời gian

Vì dấu thời gian được lưu cùng tin nhắn, bạn có thể tìm kiếm:

1. `lcm_grep` theo mốc thời gian (ví dụ `"15:00"`)
2. Lấy ID tin nhắn từ kết quả
3. Dùng `session_search(around_message_id=...)` để xem quanh mốc đó

## Yêu cầu

Hermes Agent chạy ở chế độ gateway. Không cần gói nào khác.

## Giấy phép

MIT, xem [LICENSE](LICENSE). © 2026 HiTechCloud.VN.

## Kho mã nguồn

[![CI](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-timestamp/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- GitHub: <https://github.com/hitechcloudvn/hermes-timestamp>
- GitLab: <https://gitlab.com/hitechcloudvn/hermes-timestamp>

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md)
