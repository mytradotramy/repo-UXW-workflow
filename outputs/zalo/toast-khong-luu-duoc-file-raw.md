# Toast — Không lưu được ảnh/video RAW
Yêu cầu: viết nội dung toast giữa màn hình thông báo cho user. context: ảnh/video gửi dạng RAW từ máy người A sang máy người B, máy người B không hỗ trợ xem được định dạng file này, nên zalo chặn người B không thực hiện được action Lưu ảnh/video. hãy viết thông báo ngắn gọn, vừa đủ để thông báo khi người B bấm nút Lưu ảnh/video

Tính năng: messaging

Màn: media-viewer

Trạng thái: error

Ý định: người B vừa bấm Lưu và chờ ảnh/video vào album, nhưng không có gì xảy ra. Họ cần biết ngay là chưa lưu, lý do nằm ở máy (không phải lỗi của họ hay của Zalo), để không bấm thử lại mãi.

## vi
Nội dung: Không lưu được. Máy bạn không mở được định dạng này.

## en
Body: Can't save. Your device can't open this format.

Ghi chú:
- Hành vi thật (người dùng xác nhận): máy B không mở được định dạng file. iOS không cho lưu; Android vẫn lưu được nhưng file lưu về báo lỗi, không hiển thị được. Vì vậy lý do là "không mở được", không phải "không hỗ trợ lưu" (G-005). Câu này đúng trên cả hai nền tảng.
- Giả định cần xác nhận: toast hiện khi Zalo chặn nút Lưu (chắc chắn có trên iOS). Nếu Android cũng bị chặn thì dùng chung câu này.
- Dùng chung cho ảnh và video. 2 câu ngắn, vừa toast giữa màn hình (vi 52, en 47 ký tự).
- Phá G-008 có lý do: không có câu hướng dẫn vì toast giữa màn hình phải ngắn. Câu này đã nói rõ vấn đề nằm ở file, đủ để người dùng không bấm thử lại.
- Không ghi chữ "RAW" (P-ZALO-001). Lý do gắn với máy, không gắn với Zalo (P-ZALO-003).

## Nguyên tắc đã áp dụng
- [G-005](../../rules/general.md#g-005) [locked] Nói đúng sự thật, lý do đúng với hành vi.
- [G-008](../../rules/general.md#g-008) Lỗi: nói chuyện gì xảy ra, không đổ lỗi, không chấm than (bỏ phần cách khắc phục, xem Ghi chú).
- [G-010](../../rules/general.md#g-010) Toast ≤ 2 câu; vi ≤ 140, en ≤ 120 ký tự.
- [G-011](../../rules/general.md#g-011) Đúng glossary: "lưu ảnh / lưu video" — "save photo / save video".
- [G-018](../../rules/general.md#g-018) Không mất dữ liệu nên dùng toast, không dùng hộp thoại.
- [G-016](../../rules/general.md#g-016) Chỉ giữ chữ có chức năng, vừa toast giữa màn hình.
- [G-019](../../rules/general.md#g-019) Ý quan trọng nhất (không lưu được) đứng đầu.
- [P-ZALO-001](../../products/zalo/rules.md#p-zalo-001) Đọc là hiểu, không dùng thuật ngữ kỹ thuật ("RAW").
- [P-ZALO-003](../../products/zalo/rules.md#p-zalo-003) Không gắn Zalo với điều tiêu cực; lý do gắn với máy.
