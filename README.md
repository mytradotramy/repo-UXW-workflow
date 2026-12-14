# UX Writing Platform

Repo chạy trên Claude Code. Dặn sản phẩm một lần, sau đó nhờ viết copy không phải dặn lại. Mọi copy ra song ngữ vi + en.

## Cách dùng

Mở Claude Code trong thư mục này rồi chat.

1. **Setup sản phẩm**
   > Setup sản phẩm mới: Zalo
2. **Research luật** (tùy chọn, chạy sau setup)
   > Research luật cho Zalo
   Đính kèm ảnh chụp màn hình sản phẩm tham chiếu nếu có. Che dữ liệu cá nhân trước khi gửi.
3. **Viết copy**
   > Viết copy hộp thoại xác nhận xóa cuộc trò chuyện cho Zalo
4. **Thêm sản phẩm khác** — lặp lại bước 1 với tên mới.

Kết quả nằm trong `outputs/{sản phẩm}/`.

## Xem tổng quan

```bash
python3 platform/build.py
```

Mở `platform/dist/index.html`. Trang chỉ để xem, mọi thao tác diễn ra trong Claude Code.

## Cấu trúc

- `rules/` — luật dùng chung (chung + theo domain)
- `products/{x}/` — mọi thứ riêng của sản phẩm x
- `.claude/skills/` — quy trình agent làm theo
- `outputs/` — copy đã viết
