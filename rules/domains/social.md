# Nguyên tắc UXW theo domain: social

Áp dụng cho sản phẩm có `domain: social` trong `profile.md` (nhắn tin, mạng xã hội, cộng đồng). ID dạng `D-SOC-xxx`. Ghi đè được nguyên tắc chung thường, không ghi đè nguyên tắc `[locked]`.

Điểm chung của domain: copy luôn liên quan tới **người khác**. Mỗi hành động có thể ảnh hưởng, lộ thông tin, hoặc gửi tín hiệu tới người khác, nên người dùng cần biết rõ ai thấy gì, ai bị ảnh hưởng, ai được báo.

Nguồn: D-SOC-001, 012 đến 021 từ research có dẫn chứng (`products/zalo/research.md`). D-SOC-002 đến 011 từ thông lệ phổ biến của Messenger, WhatsApp, Telegram, LINE, Instagram, Facebook. Chưa research có dẫn chứng từng nguyên tắc.

---

## Ai thấy, ai bị ảnh hưởng

### <a id="d-soc-001"></a>D-SOC-001 Nói rõ phạm vi: chỉ mình hay mọi người
`lang: all`
Hành động trên nội dung chung (xóa, thu hồi, ẩn, rời đi) phải nói ảnh hưởng tới **chỉ người dùng** hay **mọi người trong trò chuyện / nhóm**. Có cả hai lựa chọn thì đặt hai nút tách riêng, nhãn ghi rõ phạm vi.
- Đúng: "Xóa ở phía bạn" / "Delete for you" và "Thu hồi với mọi người" / "Unsend for everyone"; "Người khác vẫn xem được các tin nhắn này."
- Sai: chỉ một nút "Xóa" / "Delete" mà không nói người khác còn thấy hay không.
Nguồn: [research.md R-006](../../products/zalo/research.md#r-006) (Zalo, 14/12/2026).

### <a id="d-soc-002"></a>D-SOC-002 Nói rõ ai sẽ thấy trước khi đăng hoặc chia sẻ
`lang: all`
Nơi đăng bài, chia sẻ, cập nhật thông tin cá nhân luôn hiện đối tượng xem (công khai, bạn bè, chỉ mình bạn, danh sách tùy chọn), kể cả khi đang để mặc định. Nhãn đối tượng dùng danh từ chỉ người, không dùng biểu tượng không chữ.
- Đúng: "Bạn bè" + dòng phụ "Bạn bè của bạn sẽ thấy bài này" / "Friends" + "Your friends will see this"
- Sai: chỉ có icon quả địa cầu, hoặc nút "Đăng" / "Post" không kèm đối tượng.

### <a id="d-soc-003"></a>D-SOC-003 Nói rõ người kia có được báo không
`lang: all`
Hành động tác động tới người khác (chặn, bỏ kết bạn, báo cáo, xóa khỏi nhóm, chụp màn hình nếu có báo) phải nói người đó **có biết hay không**. Không để người dùng tự đoán.
- Đúng: "Lan sẽ không được thông báo khi bạn chặn." / "Lan won't be notified that you blocked them."
- Sai: "Chặn Lan?" / "Block Lan?" mà không nói Lan có biết không.

### <a id="d-soc-004"></a>D-SOC-004 Hoạt động của người khác chỉ hiện theo cài đặt của họ
`lang: all`
Trạng thái trực tuyến, "đã xem", lần truy cập gần nhất của người khác chỉ hiện khi họ cho phép. Khi bị ẩn thì **không đoán** và không viết copy gợi ý suy đoán. Khi người dùng tắt hiển thị của mình, nói rõ đánh đổi nếu có (thường là cũng không thấy của người khác).
- Đúng: "Nếu tắt, bạn cũng sẽ không thấy trạng thái đã xem của người khác." / "If you turn this off, you won't see read receipts from others either."
- Sai: "Lan có thể đang bận" / "Lan might be busy" khi Lan ẩn trạng thái.

---

## Nhắc tới người khác

### <a id="d-soc-005"></a>D-SOC-005 Gộp tên: tối đa 2 tên rồi "và N người khác"
`lang: all`
Khi liệt kê người (thêm vào nhóm, bày tỏ cảm xúc, đã xem, được gắn thẻ): ≤ 2 người thì ghi đủ tên; từ 3 người: 1–2 tên đầu + "và N người khác". Số N là số thật, không làm tròn.
- Đúng: "Lan và Minh"; "Lan, Minh và 3 người khác" / "Lan, Minh, and 3 others"
- Sai: "Lan, Minh, Hoa, Tuấn, Hùng đã thả tim" ; "Lan và nhiều người khác" / "Lan and many others".

### <a id="d-soc-006"></a>D-SOC-006 Gọi người khác bằng tên, không đoán giới
`lang: all`
Nói về người khác thì dùng tên hiển thị của họ. Bản en cần đại từ thì dùng "they / them". Bản vi không dùng "anh ấy", "cô ấy" khi không biết giới; lặp lại tên hoặc viết lại câu. Mở rộng G-001, không ghi đè.
- Đúng: "Lan đã rời nhóm" / "Lan left the group"; "They'll join once they accept."
- Sai: "Cô ấy đã rời nhóm" khi không biết giới; "He'll join once he accepts."

---

## Thông báo và thời gian

### <a id="d-soc-007"></a>D-SOC-007 Thông báo: ai + làm gì + ở đâu
`lang: all`
Thông báo đẩy và thông báo trong app bắt đầu bằng tên người (hoặc nhóm), rồi hành động, rồi nơi xảy ra nếu cần. Không dùng thông báo chung chung. Người dùng bật ẩn nội dung xem trước thì chỉ nói ai và loại hành động, không lộ nội dung (G-004).
- Đúng: "Lan đã nhắc tới bạn trong Gia đình" / "Lan mentioned you in Gia đình"; khi ẩn xem trước: "Tin nhắn mới từ Lan" / "New message from Lan".
- Sai: "Bạn có thông báo mới" / "You have a new notification"; hiện nội dung tin khi người dùng đã bật ẩn.

### <a id="d-soc-008"></a>D-SOC-008 Thời gian tương đối cho hoạt động gần
`lang: all`
Dưới 1 phút: "Vừa xong" / "Just now". Dưới 1 giờ: số phút. Trong ngày: số giờ hoặc giờ cụ thể. Hôm qua: "Hôm qua" / "Yesterday". Trong 7 ngày: thứ trong tuần. Cũ hơn: ngày theo G-015. Cùng một danh sách dùng một kiểu.
- Đúng: "5 phút" / "5m"; "Hôm qua" / "Yesterday"; "14/12/2026" / "Dec 14, 2026"
- Sai: "1 phút trước" cho tin vừa gửi 5 giây; "352 ngày trước" / "352 days ago".

### <a id="d-soc-009"></a>D-SOC-009 Trạng thái tin nhắn ngắn, gửi lỗi có cách sửa tại chỗ
`lang: all`
Nhãn trạng thái tin nhắn là một từ hoặc cụm ngắn, dùng cố định trong sản phẩm (đang gửi, đã gửi, đã nhận, đã xem). Gửi lỗi: nói chưa gửi được và đặt hành động thử lại ngay cạnh tin nhắn, không bắt người dùng gõ lại (G-008).
Nhãn cho trình đọc màn hình (G-001): trạng thái + hành động, không dùng từ chỉ thao tác cảm ứng ("chạm", "tap").
- Đúng: "Chưa gửi được. Chạm để thử lại" / "Not sent. Tap to retry"; nhãn trình đọc màn hình: "Tin nhắn chưa gửi được. Gửi lại" / "Message not sent. Resend"
- Sai: "Lỗi" / "Error"; bắt người dùng xóa tin rồi gửi lại; nhãn trình đọc màn hình "Chạm để thử lại".

---

## An toàn và kiểm duyệt

### <a id="d-soc-010"></a>D-SOC-010 Không gửi thay người dùng khi họ chưa xem
`lang: all`
Lời mời, tin chia sẻ, tin nhắn tự động gửi đi **dưới tên người dùng** phải cho xem trước và sửa được. Không tự gửi hàng loạt tới danh bạ. Nút ghi rõ gửi cho ai, bao nhiêu người. Mở rộng G-002, không ghi đè.
- Đúng: "Gửi lời mời cho 3 người" / "Send invite to 3 people", kèm xem trước nội dung.
- Sai: "Tiếp tục" / "Continue" rồi tự gửi lời mời tới toàn bộ danh bạ.

### <a id="d-soc-011"></a>D-SOC-011 Kiểm duyệt: nói luật nào, hậu quả gì, khiếu nại ở đâu
`lang: all`
Khi gỡ nội dung, hạn chế hoặc khóa tài khoản: nói nội dung nào bị ảnh hưởng, vi phạm tiêu chuẩn nào (link tới tiêu chuẩn), hậu quả và thời hạn, cách khiếu nại. Không buộc tội, không dùng giọng đe dọa. Người báo cáo: nói rõ báo cáo được giữ kín danh tính nếu đúng như vậy.
- Đúng: "Bài viết đã bị gỡ vì vi phạm Tiêu chuẩn cộng đồng về quấy rối. Bạn có thể khiếu nại trong 30 ngày." / "Your post was removed because it goes against our Community Standards on harassment. You can appeal within 30 days."
- Sai: "Bạn đã vi phạm quy định!" / "You violated our rules!"; không nói vi phạm gì.

---

## Nhóm

### <a id="d-soc-012"></a>D-SOC-012 Hiện số thành viên dưới tên nhóm
`lang: all`
Đầu màn trò chuyện nhóm và màn thông tin nhóm luôn có dòng phụ dưới tên nhóm: số + "thành viên". Không dùng số trong ngoặc, vì người dùng phổ thông có thể không hiểu số đó là gì.
- Đúng: "Gia đình" + dòng phụ "5 thành viên" / "Gia đình" + "5 members"
- Sai: "Gia đình (5)" ở cả hai bản; chỉ có tên nhóm.
Nguồn: [research.md R-001](../../products/zalo/research.md#r-001) (Zalo, 14/12/2026).

### <a id="d-soc-013"></a>D-SOC-013 Phân biệt "mời" và "thêm"
`lang: all`
Người được thêm phải đồng ý mới vào nhóm (do cài đặt riêng tư hoặc nhóm duyệt thành viên) thì dùng "mời / đã mời" và hiện trạng thái chờ riêng. Vào nhóm ngay thì dùng "thêm / đã thêm". Không nói "đã thêm" khi người đó chưa vào nhóm (G-005).
- Đúng: "Đã mời Lan. Lan sẽ vào nhóm khi đồng ý." / "Invited Lan. They'll join once they accept."
- Sai: "Đã thêm Lan vào nhóm" / "Lan added to the group" khi Lan chưa đồng ý.
Nguồn: [research.md R-002](../../products/zalo/research.md#r-002) (Zalo, 14/12/2026).

---

## Thu hồi tin nhắn

### <a id="d-soc-014"></a>D-SOC-014 Sau khi thu hồi, để dòng hệ thống thay cho tin
`lang: all`
Tin bị thu hồi không biến mất im lặng. Ở đúng vị trí đó hiện một dòng hệ thống: người thu hồi + "đã thu hồi một tin nhắn". Chính người dùng thì gọi là "Bạn" / "You". Không nhắc lại nội dung tin.
- Đúng: "Bạn đã thu hồi một tin nhắn" / "You unsent a message"; "Lan đã thu hồi một tin nhắn" / "Lan unsent a message"
- Sai: tin biến mất không để lại gì; "Tin nhắn đã bị xóa" / "Message deleted".
Nguồn: [research.md R-005](../../products/zalo/research.md#r-005) (Zalo, 14/12/2026).

### <a id="d-soc-015"></a>D-SOC-015 Thu hồi có giới hạn thì nói trước
`lang: all`
Thu hồi có giới hạn (thời hạn, phiên bản app của người nhận) thì nói giới hạn đó trước khi người dùng cần tới: hết hạn thì không hiện lựa chọn thu hồi hoặc nói rõ vì sao không thu hồi được. Hộp xác nhận không ngầm hứa "thu hồi là mất hẳn": người nhận có thể đã xem (G-005).
- Đúng: "Thu hồi tin nhắn? Người nhận có thể đã xem tin này." / "Unsend message? They may have already seen it."; hết hạn: "Chỉ thu hồi được trong 24 giờ sau khi gửi." / "You can only unsend within 24 hours of sending."
- Sai: "Tin nhắn sẽ biến mất với mọi người" / "This message will disappear for everyone"; nút thu hồi bấm được rồi mới báo lỗi không rõ lý do.
Nguồn: [research.md R-007](../../products/zalo/research.md#r-007) (Zalo, 14/12/2026).

---

## Tìm kiếm

### <a id="d-soc-016"></a>D-SOC-016 Kết quả chia nhóm theo loại, tên nhóm là danh từ chỉ loại
`lang: all`
Kết quả tìm kiếm chung chia nhóm theo loại (bạn bè, nhóm, tin nhắn). Tên nhóm là danh từ chỉ loại, 1–2 từ; bản en dùng số nhiều. Nhóm dài thì chỉ hiện vài mục đầu kèm "Xem thêm".
- Đúng: "Bạn bè", "Nhóm", "Tin nhắn" … "Xem thêm" / "Friends", "Groups", "Messages" … "See more"
- Sai: một danh sách trộn lẫn không tiêu đề; "Kết quả liên quan đến bạn bè của bạn" / "Results related to your friends".
Nguồn: [research.md R-008](../../products/zalo/research.md#r-008) (Zalo, 14/12/2026).

### <a id="d-soc-017"></a>D-SOC-017 Khớp ngoài tên thì nói khớp ở đâu
`lang: all`
Kết quả hiện ra vì từ khóa khớp ở chỗ khác tên (thành viên trong nhóm, người trong ảnh) thì thêm một dòng phụ nói chỗ khớp: nhãn ngắn + phần khớp.
- Đúng: nhóm "Gia đình" kèm dòng "Có thành viên: Lan" / "Includes: Lan"
- Sai: chỉ hiện "Gia đình", người dùng không hiểu vì sao nhóm này hiện ra.
Nguồn: [research.md R-009](../../products/zalo/research.md#r-009) (Zalo, 14/12/2026).

### <a id="d-soc-018"></a>D-SOC-018 Tìm ngoài danh bạ: dòng hành động lặp lại từ khóa
`lang: all`
Ngoài kết quả trong danh bạ, có một dòng hành động để tìm người chưa kết bạn: "Tìm" + loại định danh + từ khóa đang gõ. Không tự hiện người lạ khi người dùng chưa bấm.
- Đúng: "Tìm số điện thoại 0901 234 567" / "Search phone number 0901 234 567"
- Sai: "Tìm thêm" / "Search more" (không nói tìm gì, ở đâu).
Nguồn: [research.md R-010](../../products/zalo/research.md#r-010) (Zalo, 14/12/2026).

### <a id="d-soc-019"></a>D-SOC-019 Ghi số kết quả cạnh tên nhóm hoặc tab
`lang: all`
Mỗi nhóm hoặc tab kết quả ghi số kết quả ngay sau tên, ghi số thật, không làm tròn mơ hồ. Số trong ngoặc được dùng ở đây vì đứng ngay sau danh từ chỉ loại nên rõ nghĩa; khác D-SOC-012 (số thành viên dưới tên nhóm, không dùng ngoặc).
- Đúng: "Tin nhắn (24)" / "Messages (24)"
- Sai: "Tin nhắn (nhiều)" / "Messages (lots)"; tab không có số khi các tab khác có.
Nguồn: [research.md R-011](../../products/zalo/research.md#r-011) (Zalo, 14/12/2026).

---

## Tên riêng cho bạn bè

Tên người dùng tự đặt cho bạn bè (Zalo: tên gợi nhớ; sản phẩm khác: biệt danh, tên ghi chú). Dùng đúng thuật ngữ trong `glossary.md` của sản phẩm.

### <a id="d-soc-020"></a>D-SOC-020 Nói rõ ai thấy tên riêng
`lang: all`
Nơi đặt tên riêng cho bạn bè nói rõ ai thấy tên này và người kia có được báo không, đúng hành vi thật của sản phẩm (G-005). Mở rộng D-SOC-002, D-SOC-003, không ghi đè.
- Đúng: "Chỉ bạn thấy tên này. Lan không được thông báo." / "Only you can see this name. Lan won't be notified."
- Sai: chỉ có ô nhập và nút "Lưu" / "Save", không nói người kia có thấy không.
Nguồn: [research.md R-012](../../products/zalo/research.md#r-012) (Zalo, 15/12/2026).

### <a id="d-soc-021"></a>D-SOC-021 Chưa đặt tên riêng thì hiện nhãn hành động
`lang: all`
Chỗ hiện tên riêng mà chưa đặt thì hiện nhãn hành động "động từ + thuật ngữ", không để trống, không ghi "Chưa có".
- Đúng: "Đặt tên gợi nhớ" / "Set alias"
- Sai: dòng trống; "Chưa có tên gợi nhớ" / "No alias".
Nguồn: [research.md R-013](../../products/zalo/research.md#r-013) (Zalo, 15/12/2026).
