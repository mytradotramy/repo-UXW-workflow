# Toast — Không gửi được ảnh/video định dạng không hỗ trợ
Yêu cầu: viết thông báo trong trường hợp: user đang chứa ảnh/video mà device không hỗ trợ xem, user mở Gallery trong Zalo định gửi qua Zalo nhưng Zalo báo là không support định dạng này cho việc gửi

Tính năng: messaging

Màn: gallery

Trạng thái: error

Ý định: người dùng vừa chọn ảnh/video trong Gallery để gửi và bị chặn. Họ cần biết ngay là không gửi được kiểu này, và vẫn còn cách gửi, để không bỏ cuộc.

## vi
Ảnh: Không gửi được ảnh định dạng này. Bạn có thể gửi dưới dạng file.

Video: Không gửi được video định dạng này. Bạn có thể gửi dưới dạng file.

## en
Photo: Can't send photos in this format. Send as a file instead.

Video: Can't send videos in this format. Send as a file instead.

Ghi chú:
- Hành vi (người dùng xác nhận): định dạng này không gửi được như ảnh/video thường, nhưng gửi được qua tính năng gửi file.
- Tách bản ảnh và video (người dùng chốt). Bản en dùng số nhiều ("photos", "videos") vì đây là quy định chung cho mọi ảnh/video định dạng này, không riêng tấm đang chọn; câu sau bỏ "it" cho khớp. Chủ ngữ là ảnh/video, không phải "định dạng" (người dùng góp ý).
- Giữ lý do "định dạng": thiếu lý do, người dùng dễ nghĩ do mạng và thử lại mãi; có lý do thì họ hiểu vì sao gửi dạng file lại được. "Định dạng này" nói đúng nguyên nhân mà không cần thuật ngữ.
- 2 câu ngắn, vừa toast giữa màn hình (vi tối đa 66, en tối đa 57 ký tự).
- Không ghi chữ "RAW" (P-ZALO-001). Không nói Zalo không hỗ trợ (P-ZALO-003).
- Bản vi dùng "Bạn có thể…" để không nghe như ra lệnh; bản en dùng câu mệnh lệnh ngắn, tự nhiên với người đọc tiếng Anh.
- "File" giữ nguyên trong bản vi vì người dùng Zalo đã quen với tính năng gửi file (G-014).

## Nguyên tắc đã áp dụng
- [G-005](../../rules/general.md#g-005) [locked] Nói đúng sự thật; cách gửi khác đã được xác nhận.
- [G-008](../../rules/general.md#g-008) Lỗi: nói chuyện gì xảy ra + cách khắc phục, không đổ lỗi, không chấm than.
- [G-010](../../rules/general.md#g-010) Toast ≤ 2 câu; vi ≤ 140, en ≤ 120 ký tự.
- [G-011](../../rules/general.md#g-011) Đúng glossary và cùng mẫu câu lỗi "Không … được …".
- [G-014](../../rules/general.md#g-014) Tiếng Việt đủ dấu, chỉ giữ từ tiếng Anh người dùng đã quen ("file").
- [G-018](../../rules/general.md#g-018) Không mất dữ liệu nên dùng toast, không dùng hộp thoại.
- [G-019](../../rules/general.md#g-019) Ý quan trọng nhất (không gửi được) đứng đầu.
- [P-ZALO-001](../../products/zalo/rules.md#p-zalo-001) Đọc là hiểu, không dùng thuật ngữ kỹ thuật ("RAW").
- [P-ZALO-003](../../products/zalo/rules.md#p-zalo-003) Không gắn Zalo với điều tiêu cực.
