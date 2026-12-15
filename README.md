# UX Writing Platform

Dặn AI về sản phẩm **một lần**, sau đó nhờ viết UX copy bao nhiêu lần cũng không phải dặn lại. Mọi copy đều ra song ngữ tiếng Việt và tiếng Anh, theo đúng giọng và luật viết của sản phẩm.

Bạn không cần biết code. Mọi việc đều làm bằng cách chat với Claude Code.

---

## Chuẩn bị

1. Cài **Claude Code** (app Claude trên máy tính, tab **Code**).
2. Tải thư mục repo này về máy.
3. Trong Claude Code, chọn **mở thư mục** → chọn thư mục repo này.
4. Bắt đầu chat như chat với một đồng nghiệp.

Chỉ cần thêm nếu muốn research luật (bước 2 bên dưới):
- Máy **macOS**, đã cài Xcode Command Line Tools (để lưu và đánh dấu ảnh chụp màn hình). Thiếu công cụ thì agent sẽ báo và hướng dẫn cài.
- Kết nối **Mobbin** trong Claude Code (không bắt buộc, có thì research nhanh và đủ hơn).

---

## Cách dùng

### Bước 1 — Setup sản phẩm

Gõ:
> Setup sản phẩm mới: {tên sản phẩm}

Agent sẽ phỏng vấn bạn vài lượt, mỗi lượt 2–4 câu: sản phẩm làm gì, người dùng là ai, giọng văn thế nào, xưng hô ra sao, thuật ngữ chính, các tính năng và màn hình. Có sẵn tài liệu, link hay ảnh thì gửi luôn, agent đọc trước rồi chỉ hỏi phần còn thiếu.

Mất khoảng 10–15 phút. Cuối cùng agent hỏi có muốn research luật không.

### Bước 2 — Research luật (tùy chọn)

Gõ:
> Research luật cho {tên sản phẩm}

- Agent hỏi bạn có ảnh chụp màn hình từ app tham khảo không. Có thì dán thẳng vào chat. **Che thông tin cá nhân trước khi gửi** (tên, số điện thoại, ảnh đại diện, tin nhắn), hoặc để agent che giúp.
- Agent đề xuất 3–5 app tham khảo, bạn xác nhận.
- Agent tìm điểm chung giữa các app và đề xuất luật viết, mỗi luật có dẫn chứng.
- Bạn **duyệt từng luật**: Duyệt / Sửa / Loại. Chỉ luật đã duyệt mới được dùng khi viết copy.

Muốn duyệt tiếp những luật còn chờ từ lần trước:
> Duyệt luật đề xuất cho {tên sản phẩm}

### Bước 3 — Viết copy

Gõ, càng cụ thể càng tốt:
> Viết copy hộp thoại xác nhận xóa cuộc trò chuyện cho {tên sản phẩm}

Thiếu thông tin gì, agent hỏi đúng mục đó (thuộc tính năng nào, màn nào, trạng thái nào). Với hành động không hoàn tác được, agent sẽ hỏi rõ **chuyện gì xảy ra sau đó** (mất vĩnh viễn hay khôi phục được, có ảnh hưởng người khác không). Agent không tự đoán, nên hãy trả lời theo đúng cách sản phẩm hoạt động.

Kết quả hiện ngay trong chat và được lưu thành file, ví dụ:

```
## vi
Tiêu đề: Xóa trò chuyện?
Nội dung: Tin nhắn sẽ bị xóa khỏi tài khoản của bạn và không khôi phục được. Người khác vẫn xem được các tin nhắn này.
Nút: Xóa | Hủy

## en
Title: Delete this conversation?
Body: Messages will be deleted from your account for good. Others can still see them.
Buttons: Delete | Cancel
```

File lưu ở `outputs/{tên sản phẩm}/`, mỗi màn một file, kèm danh sách luật đã áp dụng.

Muốn sửa thì cứ nói tiếp trong chat: *"ngắn hơn"*, *"bỏ chữ 'vĩnh viễn'"*, *"nút phụ đổi thành 'Để sau'"*.

### Bước 4 — Thêm sản phẩm khác

Lặp lại bước 1 với tên sản phẩm mới. Mỗi sản phẩm có bộ giọng văn và luật riêng, viết cùng một màn sẽ ra hai giọng khác nhau.

---

## Muốn thay đổi gì đó

Cứ nói với agent, không cần tự mở file:

| Muốn | Gõ ví dụ |
| --- | --- |
| Bổ sung thông tin sản phẩm | *Bổ sung thông tin cho {tên sản phẩm}: thêm tính năng thanh toán* |
| Đổi giọng văn, xưng hô | *Đổi cách xưng hô của {tên sản phẩm}: gọi người dùng là "bạn", không dùng "nhé"* |
| Thêm thuật ngữ | *Thêm vào glossary của {tên sản phẩm}: "nhóm" / "group", không dùng "group chat"* |
| Thêm luật viết riêng | *Thêm luật cho {tên sản phẩm}: nút tối đa 2 từ* |
| Rà lại copy có sẵn | *Rà copy này theo luật của {tên sản phẩm}: …* |

---

## Xem tổng quan

Platform là trang web để **xem lại** toàn bộ: các tầng luật, thông tin từng sản phẩm, copy đã viết (so sánh cùng một màn giữa hai sản phẩm), kết quả research. Trang chỉ để xem, mọi thao tác vẫn làm trong Claude Code.

Để cập nhật trang sau khi thêm sản phẩm hoặc sửa luật, gõ:
> Cập nhật platform

Rồi mở file `platform/dist/index.html` bằng trình duyệt (nhấp đúp vào file). Trang có 5 mục, xếp theo thứ tự làm việc: Cách dùng, Sản phẩm, Research, Luật, Copy đã viết.

Cập nhật trang cần Python 3. Thiếu thì agent sẽ báo và hướng dẫn cài.

---

## Gặp vấn đề

| Tình huống | Làm gì |
| --- | --- |
| Agent không chịu viết, bảo sản phẩm chưa setup | Đúng như thiết kế. Chạy bước 1 cho sản phẩm đó, hoặc trả lời các câu agent hỏi bù. |
| Agent hỏi lại quá nhiều | Ghi rõ trong câu lệnh: màn nào, nút hay hộp thoại hay thông báo, trạng thái gì (xác nhận, lỗi, trống…). |
| Research báo không lưu được ảnh | Kéo file ảnh vào thư mục mà agent chỉ. |
| Research báo chưa kết nối Mobbin | Vẫn research được bằng ảnh bạn gửi và web. Muốn dùng Mobbin thì kết nối trong Claude Code rồi chạy lại. |
| Copy chưa đúng ý dù đã sửa nhiều lần | Có thể thiếu luật hoặc giọng văn chưa rõ. Nói với agent để thêm luật (xem mục "Muốn thay đổi gì đó"). |

---

## Thư mục trong repo

| Thư mục | Chứa gì |
| --- | --- |
| `outputs/` | Copy đã viết, chia theo sản phẩm. **Đây là chỗ bạn hay mở nhất.** |
| `products/` | Thông tin, giọng văn, thuật ngữ, luật riêng của từng sản phẩm |
| `rules/` | Luật dùng chung cho mọi sản phẩm và theo lĩnh vực |
| `platform/` | Trang web xem tổng quan |
| `.claude/skills/` | Quy trình agent làm theo. Không cần đụng tới. |
