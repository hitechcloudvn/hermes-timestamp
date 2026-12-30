<p align="center"><img src="images/banner-vi.png" alt="Hermes Timestamp"></p>

# Showcase: Hermes Timestamp

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Gắn ngày giờ vào đầu mỗi tin nhắn người dùng trong Hermes Agent.

Tải về: [PowerPoint](hermes-timestamp-vi.pptx) · [PDF](hermes-timestamp-vi.pdf)

## Có mốc thời gian thì khác gì

| Trước đây | Với dự án này |
| --- | --- |
| Mô hình đọc tin nhắn mà không biết tin đến lúc nào | Mỗi tin nhắn người dùng bắt đầu bằng ngày và giờ |
| Khó tìm lại "ba giờ chiều qua mình hỏi gì?" | Tìm trong lịch sử theo giờ, ví dụ 15:00 |
| Không thể sửa từng ứng dụng chat để gửi kèm giờ | Một hook ở gateway dùng cho mọi kênh |

## Cố ý làm gọn

<img src="images/features-vi.png" alt="Đóng dấu tin người dùng; Tìm lại được; Không đụng tới lệnh; Không đụng tới tin của bot">

## Một hook, bốn bước

<img src="images/flow-vi.png" alt="Tin nhắn đến → Lọc → Viết lại → Lưu">

## Các tệp chính

| Thành phần | Nhiệm vụ |
| --- | --- |
| __init__.py | Hook và register(ctx), khoảng 40 dòng |
| plugin.yaml | Tên, phiên bản và hook cung cấp |
| .github/workflows/ | CI và phát hành |

## Cài trong ba bước

1. Clone kho vào ~/.hermes/plugins
2. Thêm hermes-timestamp vào plugins.enabled trong config.yaml
3. Khởi động lại gateway rồi gửi một tin nhắn

```bash
git clone https://github.com/hitechcloudvn/hermes-timestamp.git \
  ~/.hermes/plugins/hermes-timestamp

# config.yaml
#   plugins:
#     enabled:
#       - hermes-timestamp
# then restart the Hermes gateway
```

## Giới hạn cần biết

- **Theo giờ máy chủ.** Mốc giờ lấy theo đồng hồ và múi giờ của máy chạy gateway, không có thiết lập múi giờ
- **Định dạng cố định.** Định dạng nằm trong mã nguồn và không có năm
- **Chỉ ở gateway.** Áp dụng cho tin nhắn đi qua Hermes gateway
- **Chưa có kiểm thử tự động.** Kho hiện chưa có bộ test

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hermes-timestamp-vi.pdf)
