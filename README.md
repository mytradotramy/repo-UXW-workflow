# UX Writing Platform

Dặn Claude về sản phẩm **một lần**, sau đó nhờ viết UX copy bao nhiêu lần cũng đúng giọng. Copy luôn có cả tiếng Việt và tiếng Anh. Không cần biết code, mọi việc làm bằng cách chat.

---

## Chuẩn bị

1. Cài **Claude Code** (app Claude trên máy tính, tab **Code**).
2. Tải repo này về máy, rồi trong Claude Code chọn **mở thư mục** → thư mục repo.
3. Chat như với đồng nghiệp.

Muốn research nguyên tắc thì cần thêm: máy **macOS** có Xcode Command Line Tools (thiếu thì Claude báo cách cài), và nên kết nối **Mobbin** trong Claude Code.

---

## Cách dùng

**1. Setup sản phẩm** (~10–15 phút)
> Setup sản phẩm mới: {tên sản phẩm}

Claude hỏi vài lượt: sản phẩm làm gì, người dùng, giọng văn, xưng hô, thuật ngữ, tính năng, màn hình. Có tài liệu, link, ảnh thì gửi luôn để Claude hỏi ít hơn.

**2. Research nguyên tắc** (tùy chọn)
> Research nguyên tắc cho {tên sản phẩm}

Gửi ảnh chụp app tham khảo nếu có (**che thông tin cá nhân**, hoặc để Claude che). Claude đề xuất nguyên tắc kèm dẫn chứng, bạn **Duyệt / Sửa / Loại** từng nguyên tắc. Chỉ nguyên tắc đã duyệt mới được dùng. Duyệt tiếp nguyên tắc còn chờ: *"Duyệt nguyên tắc đề xuất cho {tên sản phẩm}"*.

**3. Viết copy**
> Viết copy hộp thoại xác nhận xóa cuộc trò chuyện cho {tên sản phẩm}

Thiếu gì Claude hỏi đúng mục đó. Với hành động không hoàn tác được, hãy trả lời đúng cách sản phẩm hoạt động (mất hẳn hay khôi phục được, có ảnh hưởng người khác không), Claude không tự đoán.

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

Mỗi màn lưu một file trong `outputs/{tên sản phẩm}/`, kèm câu bạn đã gõ và nguyên tắc đã theo. Muốn sửa cứ nói tiếp: *"ngắn hơn"*, *"nút phụ đổi thành 'Để sau'"*.

**4. Thêm sản phẩm khác:** lặp lại bước 1. Mỗi sản phẩm có giọng và nguyên tắc riêng.

---

## Muốn thay đổi gì đó

Cứ nói với Claude, không cần mở file:

| Muốn | Gõ ví dụ |
| --- | --- |
| Bổ sung thông tin sản phẩm | *Bổ sung thông tin cho {tên sản phẩm}: thêm tính năng thanh toán* |
| Đổi giọng văn, xưng hô | *Đổi cách xưng hô của {tên sản phẩm}: gọi người dùng là "bạn"* |
| Thêm thuật ngữ | *Thêm vào glossary của {tên sản phẩm}: "nhóm" / "group"* |
| Thêm nguyên tắc riêng | *Thêm nguyên tắc cho {tên sản phẩm}: nút tối đa 2 từ* |
| Rà copy có sẵn | *Rà copy này theo nguyên tắc của {tên sản phẩm}: …* |
| Kiểm tra nguyên tắc mới có làm copy tệ đi không | *Chạy eval, so với lần trước* |

---

## Xem tổng quan

> Cập nhật platform

Rồi mở `platform/dist/index.html` bằng trình duyệt. Trang có 5 mục: Cách dùng, Sản phẩm, Research, Nguyên tắc, Copy đã viết. Bấm thẻ một sản phẩm để xem chi tiết; câu lệnh nào cũng có nút **Sao chép**. Trang chỉ để xem, cần Python 3 để cập nhật (thiếu thì Claude báo cách cài).

---

## Gặp vấn đề

| Tình huống | Làm gì |
| --- | --- |
| Claude không viết, bảo sản phẩm chưa setup | Chạy bước 1, hoặc trả lời các câu Claude hỏi bù. |
| Claude hỏi lại quá nhiều | Ghi rõ: màn nào, loại gì (nút, hộp thoại, thông báo…), trạng thái gì (xác nhận, lỗi, trống…). |
| Research không lưu được ảnh | Kéo file ảnh vào thư mục Claude chỉ. |
| Research báo chưa kết nối Mobbin | Vẫn research được bằng ảnh và web. Muốn dùng Mobbin thì kết nối rồi chạy lại. |
| Copy chưa đúng ý dù sửa nhiều lần | Thêm nguyên tắc hoặc làm rõ giọng văn (xem "Muốn thay đổi gì đó"). |
| Platform chưa thấy thay đổi | Gõ "Cập nhật platform", tải lại trang. Favicon vẫn cũ thì đóng tab mở lại. |
| Ảnh research không hiện | Mở bằng Safari hoặc Chrome, không dùng khung xem trước trong app. |

---

## Thư mục

| Thư mục | Chứa gì |
| --- | --- |
| `outputs/` | Copy đã viết, theo sản phẩm (xem dễ hơn ở platform) |
| `products/` | Thông tin, giọng văn, thuật ngữ, nguyên tắc riêng từng sản phẩm |
| `rules/` | Nguyên tắc chung và theo lĩnh vực |
| `platform/` | Trang web xem tổng quan |
| `evals.yaml` | Màn mẫu để kiểm tra chất lượng khi sửa nguyên tắc |
| `.claude/skills/` | Quy trình Claude làm theo, không cần đụng tới |
