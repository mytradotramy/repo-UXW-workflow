# Zalo — Nguyên tắc UXW của sản phẩm (đã duyệt)

Chỉ chứa nguyên tắc đã duyệt. Ghi đè nguyên tắc chung thì ghi `Ghi đè: G-xxx`. Không ghi đè nguyên tắc `[locked]`.

### <a id="p-zalo-001"></a>P-ZALO-001 Đọc là hiểu, không cần hướng dẫn
`lang: all`
Người dùng Zalo không đọc hướng dẫn. Mỗi đoạn copy phải hiểu được ngay khi đọc: không bắt người dùng xem hướng dẫn hay nhớ màn khác ("như đã nói", "xem hướng dẫn"), không dùng thuật ngữ kỹ thuật (máy chủ, bộ nhớ đệm, token, server, cache). Từ người dùng Zalo đã quen như "đồng bộ", "sao lưu" thì được dùng.
- Đúng: "Chưa gửi được ảnh. Kiểm tra mạng rồi thử lại." / "Photo not sent. Check your connection and try again."
- Sai: "Lỗi máy chủ, xem hướng dẫn để khắc phục." / "Server error. See the help guide."
Nguồn: bài founder (người dùng đại chúng "chỉ mở ứng dụng lên và cố gắng hoàn thành một nhu cầu").

### <a id="p-zalo-002"></a>P-ZALO-002 Tin nhắn hệ thống nói rõ ai thêm ai
`lang: all`
Khi có người được thêm vào nhóm, trong trò chuyện hiện một dòng hệ thống: người thêm + hành động + người được thêm. Chính người dùng thì gọi là "Bạn" / "You". Mọi thành viên đều biết ai đưa ai vào nhóm.
- Đúng: "Bạn đã thêm Lan và Minh vào nhóm" / "You added Lan and Minh"
- Sai: "Có thành viên mới" / "New member joined"
Nguồn: [research.md R-003](research.md#r-003) (14/12/2026).

### <a id="p-zalo-003"></a>P-ZALO-003 Không gắn Zalo với hình ảnh tiêu cực
`lang: all`
Không viết Zalo là chủ thể của điều tiêu cực với người dùng: chiếm bộ nhớ, làm nặng máy, chậm máy, tốn pin. Khi cần nói chi phí (dung lượng, dữ liệu), gắn con số với nội dung (video, file, bản sao lưu), không gắn với Zalo. Chi phí vẫn phải nói rõ trước khi người dùng làm (G-002, G-005); nguyên tắc này chỉ đổi cách nói, không cho giấu. Mở rộng `voice.md` ("Tuyệt đối không"), không ghi đè nguyên tắc chung.
- Đúng: "Kích cỡ: 45 MB" / "Size: 45 MB" kèm nút xem video.
- Sai: "Zalo sẽ chiếm thêm 45 MB trên máy." / "Zalo will take up 45 MB more on your device."
Nguồn: người dùng duyệt khi viết [outputs/zalo/button-xem-video-nang.md](../../outputs/zalo/button-xem-video-nang.md) (16/12/2026).
