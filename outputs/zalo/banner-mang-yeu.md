# Banner — Mạng yếu
Tính năng: messaging (màn chat-detail)

Trạng thái: offline (mạng yếu, chưa mất hẳn)

Ý định: người dùng đang nhắn tin, mạng chậm, lo tin không đi. Cần biết: mạng yếu, tin sẽ tự gửi, không phải làm gì.

## vi
Nội dung: Kết nối mạng yếu. Zalo sẽ tự gửi tin nhắn khi mạng ổn định.

## en
Body: Weak connection. Zalo will send your messages automatically once it improves.

Ghi chú:
- Không có nút: hành vi là tự gửi, người dùng không cần thao tác (G-016). Tin nào lỗi hẳn thì dùng nhãn tại tin theo D-SOC-009, không thuộc banner này.
- Banner, không dùng dialog: mạng yếu không gây mất dữ liệu (G-018).
- Banner phải được trình đọc màn hình đọc khi xuất hiện (live region, mức polite); không chỉ báo bằng màu/icon (G-001).
- Mất mạng hoàn toàn cần copy riêng, chưa viết.
- Đã ghi hành vi "mạng yếu" vào `products/zalo/catalog.yaml` theo xác nhận của người dùng.

## Nguyên tắc đã áp dụng
- [G-001](../../rules/general.md#g-001) [locked] Không truyền thông tin chỉ bằng màu/icon; banner có chữ, đọc được bằng trình đọc màn hình.
- [G-005](../../rules/general.md#g-005) [locked] Nói đúng hành vi đã xác nhận: tin tự gửi khi mạng ổn định.
- [G-008](../../rules/general.md#g-008) Nói chuyện gì xảy ra + hướng xử lý, không đổ lỗi, không chấm than.
- [G-010](../../rules/general.md#g-010) ≤ 2 câu; vi 59/140 ký tự, en 77/120 ký tự.
- [G-016](../../rules/general.md#g-016) Không thêm nút thừa khi không cần thao tác.
- [G-018](../../rules/general.md#g-018) Mức cảnh báo nhẹ (banner) tương xứng rủi ro.
- [G-019](../../rules/general.md#g-019) Nguyên nhân đứng đầu, rồi điều người dùng quan tâm (tin nhắn).
- [G-020](../../rules/general.md#g-020) Giọng trấn an, không đùa.
- [D-SOC-009](../../rules/domains/social.md#d-soc-009) Phân biệt với trạng thái gửi lỗi tại từng tin.
- [P-ZALO-001](../../products/zalo/rules.md#p-zalo-001) Không thuật ngữ kỹ thuật, đọc là hiểu.
