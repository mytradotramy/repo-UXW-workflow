# Banner — Mất mạng
Tính năng: messaging (màn chat-detail)

Trạng thái: offline (mất mạng hoàn toàn)

Ý định: người dùng đang nhắn tin, mất mạng, lo tin không đi. Cần biết: không có mạng, tin sẽ tự gửi khi có mạng lại, không phải gửi lại.

## vi
Nội dung: Không có kết nối mạng. Zalo sẽ tự gửi tin nhắn khi có mạng trở lại.

## en
Body: No connection. Zalo will send your messages automatically once you're back online.

Ghi chú:
- Cùng mẫu câu với [banner-mang-yeu.md](banner-mang-yeu.md): nguyên nhân + Zalo tự gửi (G-011). Hai banner chỉ khác vế đầu để người dùng phân biệt "yếu" và "mất hẳn".
- Không có nút và không bảo "kiểm tra mạng": hành vi là tự gửi, nội dung giữ ≤ 2 câu (G-010, G-016). Tin nào lỗi hẳn thì dùng nhãn tại tin theo D-SOC-009.
- Banner phải được trình đọc màn hình đọc khi xuất hiện (live region, mức polite); không chỉ báo bằng màu/icon (G-001).
- Đã ghi hành vi "mất mạng" vào `products/zalo/catalog.yaml` theo xác nhận của người dùng.

## Nguyên tắc đã áp dụng
- [G-001](../../rules/general.md#g-001) [locked] Không truyền thông tin chỉ bằng màu/icon; banner có chữ, đọc được bằng trình đọc màn hình.
- [G-005](../../rules/general.md#g-005) [locked] Nói đúng hành vi đã xác nhận: tin tự gửi khi có mạng trở lại.
- [G-008](../../rules/general.md#g-008) Nói chuyện gì xảy ra + hướng xử lý, không đổ lỗi, không chấm than.
- [G-010](../../rules/general.md#g-010) ≤ 2 câu; vi 67/140 ký tự, en 82/120 ký tự.
- [G-011](../../rules/general.md#g-011) Cùng mẫu câu với banner mạng yếu.
- [G-016](../../rules/general.md#g-016) Không thêm nút thừa khi không cần thao tác.
- [G-018](../../rules/general.md#g-018) Banner, không dialog: không mất dữ liệu.
- [G-019](../../rules/general.md#g-019) Nguyên nhân đứng đầu, rồi điều người dùng quan tâm (tin nhắn).
- [G-020](../../rules/general.md#g-020) Giọng trấn an, không đùa.
- [D-SOC-009](../../rules/domains/social.md#d-soc-009) Phân biệt với trạng thái gửi lỗi tại từng tin.
- [P-ZALO-001](../../products/zalo/rules.md#p-zalo-001) Không thuật ngữ kỹ thuật, đọc là hiểu.
