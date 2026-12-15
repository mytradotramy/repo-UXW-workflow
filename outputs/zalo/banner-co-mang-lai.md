# Banner — Có mạng lại
Tính năng: messaging (màn chat-detail)

Trạng thái: success (vừa có mạng sau khi mạng yếu hoặc mất mạng)

Ý định: người dùng vừa thấy banner mạng yếu/mất mạng, đang chờ. Cần biết: mạng đã ổn, có thể nhắn bình thường.

## vi
Nội dung: Đã có mạng trở lại

## en
Body: You're back online

Ghi chú:
- Câu kết thúc chuỗi [banner-mang-yeu.md](banner-mang-yeu.md) và [banner-mat-mang.md](banner-mat-mang.md); vi lặp lại "có mạng trở lại" của banner mất mạng (G-011).
- Không nói "đã gửi tin nhắn": banner hiện ngay khi có mạng, lúc đó tin chờ có thể chưa gửi xong. Trạng thái từng tin do nhãn tại tin đảm nhận (G-005, D-SOC-009).
- Không chấm than: việc thường ngày, voice không dùng chấm than (G-013, voice.md).
- Giả định cần xác nhận: banner tự ẩn sau vài giây, không có nút đóng. Nếu không tự ẩn thì cần thêm nút.
- Trình đọc màn hình đọc khi xuất hiện (live region, mức polite) (G-001).

## Nguyên tắc đã áp dụng
- [G-001](../../rules/general.md#g-001) [locked] Có chữ, không chỉ đổi màu banner; đọc được bằng trình đọc màn hình.
- [G-005](../../rules/general.md#g-005) [locked] Không hứa tin đã gửi khi chưa chắc.
- [G-010](../../rules/general.md#g-010) Ngắn; vi 18/140 ký tự, en 18/120 ký tự.
- [G-011](../../rules/general.md#g-011) Cùng mẫu với banner mất mạng.
- [G-013](../../rules/general.md#g-013) Không dấu chấm cuối nhãn ngắn, không chấm than.
- [G-020](../../rules/general.md#g-020) Thành công nhẹ nhàng, không đùa.
- [D-SOC-009](../../rules/domains/social.md#d-soc-009) Trạng thái gửi nằm tại từng tin.
- [P-ZALO-001](../../products/zalo/rules.md#p-zalo-001) Không thuật ngữ kỹ thuật.
