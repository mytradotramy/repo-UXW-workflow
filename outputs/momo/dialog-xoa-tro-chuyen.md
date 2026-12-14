# Dialog — Xóa trò chuyện
Tính năng: chat (Trò chuyện)

Trạng thái: confirm

Ý định: người dùng đang ở danh sách trò chuyện, muốn dọn một trò chuyện với bạn từng chuyển tiền qua lại. Họ lo mất bằng chứng tiền đã chuyển. Cần biết: chỉ xóa phía mình, người kia vẫn thấy, giao dịch không mất. Làm tiếp: xóa hoặc hủy.

## vi
Tiêu đề: Xóa trò chuyện với Lan?
Nội dung: Tin nhắn chỉ bị xóa ở phía bạn, Lan vẫn xem được. Các giao dịch với Lan vẫn còn trong lịch sử giao dịch.
Nút: Xóa | Hủy

## en
Title: Delete chat with Lan?
Body: This only deletes messages for you, so Lan can still see them. Transactions with Lan stay in your transaction history.
Buttons: Delete | Cancel

Ghi chú:
- Không dùng "nhé", emoji hay giọng vui: đây là xác nhận xóa, `voice.md` cấm. Giọng thân thiện của MoMo chỉ thể hiện ở cách nói thẳng, trấn an ("vẫn còn"), không ở từ đệm.
- Không nói "không khôi phục được": `behavior` trong catalog chưa ghi có khôi phục được hay không (G-005). Xác nhận rồi bổ sung nếu đúng là mất hẳn.
- "trò chuyện / chat" trong glossary còn `[?]`, cần đối chiếu UI thật.
- Độ dài: tiêu đề vi 23 / en 21; nội dung vi 104 / en 117 ký tự.

## Luật đã áp dụng
- [G-003](../../rules/general.md#g-003) [locked] Nói rõ điều gì mất đi trước hành động xóa.
- [G-005](../../rules/general.md#g-005) [locked] Không nói điều chưa xác nhận (khôi phục được hay không).
- [G-007](../../rules/general.md#g-007) Nút chính lặp động từ tiêu đề: "Xóa | Hủy".
- [G-010](../../rules/general.md#g-010) Tiêu đề vi ≤ 50 / en ≤ 40; nội dung ≤ 2 câu, vi ≤ 140 / en ≤ 120 ký tự.
- [G-011](../../rules/general.md#g-011) Thuật ngữ theo glossary: trò chuyện / chat, tin nhắn / message, lịch sử giao dịch / transaction history.
- [G-018](../../rules/general.md#g-018) Dùng hộp thoại vì xóa dữ liệu; không phóng đại thành cảnh báo đỏ.
- [G-019](../../rules/general.md#g-019) Phạm vi xóa (chỉ phía bạn) đứng đầu nội dung.
- [G-020](../../rules/general.md#g-020) Xác nhận xóa: giọng nghiêm túc, rõ ràng.
- [D-FIN-010](../../rules/domains/finance.md#d-fin-010) Nói rõ giao dịch vẫn còn trong lịch sử giao dịch.
