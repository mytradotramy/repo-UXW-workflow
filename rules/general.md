# Nguyên tắc UXW chung

Áp dụng cho mọi sản phẩm. Domain và sản phẩm được ghi đè nguyên tắc thường (ghi rõ `Ghi đè: G-xxx`), **không được ghi đè nguyên tắc `[locked]`**.

Định dạng mỗi nguyên tắc: ID, tên, `lang`, mô tả, ví dụ đúng/sai. Tiêu đề nguyên tắc có anchor để output link tới: `### <a id="g-021"></a>G-021 Tên nguyên tắc` (áp dụng cho cả nguyên tắc domain và sản phẩm). Nguyên tắc có số ghi giới hạn riêng từng ngôn ngữ (tiếng Việt thường dài hơn 10–30%).

Được phá nguyên tắc thường khi có lý do rõ, và phải ghi lý do vào phần "Ghi chú" của output.

Nguồn chính: Nick DiLallo, [This is good UX writing](https://uxdesign.cc/this-is-good-ux-writing-10c4b956a6c3).

**Phép thử chung:** với mỗi dòng chữ, hỏi "Bỏ dòng này đi, người dùng có bị lạc, khó làm hoặc hiểu sai hơn không?" Không thì bỏ.

---

## Nguyên tắc locked

### <a id="g-001"></a>G-001 [locked] Bao gồm mọi người
`lang: all`
- Truy cập được: không truyền thông tin chỉ bằng màu, icon hay vị trí. Nút/link nêu rõ hành động khi đọc tách khỏi ngữ cảnh. Nút chỉ có icon và ảnh có ý nghĩa phải có nhãn / alt-text cho trình đọc màn hình.
- Không định kiến về giới, sắc tộc, khả năng, xu hướng tính dục, hoàn cảnh.
- Không giả định người dùng là ai (đã kết hôn, có con, nhìn được, nghe được, cầm nắm được…).
- Đúng: "Xem điều khoản" / "View terms"; "Mời người thân" / "Invite family"
- Sai: "Bấm vào đây" / "Click here"; báo lỗi chỉ bằng viền đỏ; "Gửi cho vợ/chồng bạn" / "Send to your wife".

### <a id="g-002"></a>G-002 [locked] Không dark pattern
`lang: all`
Không ép, không lừa người dùng. Nút từ chối trung tính, không mỉa mai (confirmshaming). Không tạo khẩn cấp hay khan hiếm giả. Không giấu chi phí, điều kiện, hay tự động gia hạn.
- Đúng: "Không, cảm ơn" / "No thanks"
- Sai: "Không, tôi không thích tiết kiệm" / "No, I hate saving money"; "Chỉ còn 2 phút!" khi không có hạn thật.

### <a id="g-003"></a>G-003 [locked] Nói rõ hậu quả trước hành động không hoàn tác
`lang: all`
Xóa, thanh toán, gửi, rời nhóm, hủy gói: hộp xác nhận phải nói điều gì mất đi hoặc không lấy lại được.
- Đúng: "Tin nhắn sẽ bị xóa vĩnh viễn và không khôi phục được." / "These messages will be deleted for good."
- Sai: "Bạn có chắc không?" / "Are you sure?" (không nói hậu quả).

### <a id="g-004"></a>G-004 [locked] Minh bạch về quyền riêng tư
`lang: all`
Xin quyền hoặc dữ liệu phải nói dùng để làm gì. Không hiện đầy đủ dữ liệu nhạy cảm (số thẻ, mật khẩu, mã OTP trong thông báo đẩy).
- Đúng: "Cho phép truy cập danh bạ để tìm bạn bè đang dùng ứng dụng." / "Allow contact access to find friends who already use the app."
- Sai: "Cho phép truy cập danh bạ?" / "Allow contact access?"; "Thẻ 4111 1111 1111 1234".

### <a id="g-005"></a>G-005 [locked] Nói đúng sự thật
`lang: all`
Không hứa tuyệt đối khi không đảm bảo được ("100% an toàn", "miễn phí" khi có phí). Điều khoản, phí, điều kiện, thời gian chờ phải có hoặc dẫn tới được ngay tại chỗ. Không biết thì nói không biết, không bịa lý do hay con số. Có số liệu thật thì dùng số thật.
- Đúng: "Miễn phí 30 ngày đầu, sau đó 59.000 ₫/tháng." / "Free for 30 days, then $2.49/month."
- Sai: "Hoàn toàn miễn phí!" / "Totally free!" khi có phí sau dùng thử.

---

## Nguyên tắc thường

### <a id="g-006"></a>G-006 Nút: động từ + đối tượng, ngắn
`lang: all`
Nút bắt đầu bằng động từ, nói đúng việc sẽ xảy ra.
Giới hạn: **vi ≤ 25 ký tự, en ≤ 20 ký tự**.
Nút chính của hộp thoại xác nhận được chỉ có động từ khi động từ đứng một mình đã đủ nghĩa (Xóa, Chặn, Gửi). Động từ đứng một mình mơ hồ thì thêm đối tượng (Rời nhóm, không phải Rời).
- Đúng: "Gửi lại mã" / "Resend code"; "Xóa" / "Delete" dưới tiêu đề "Xóa ảnh?"; "Rời nhóm" / "Leave group"
- Sai: "OK", "Tiếp tục" khi không rõ tiếp tục gì; "Rời" / "Leave".

### <a id="g-007"></a>G-007 Nút xác nhận lặp lại động từ của tiêu đề
`lang: all`
Tiêu đề hỏi "Xóa…?" thì nút chính là "Xóa", không phải "Có"/"OK". Nút phụ:
- **"Hủy" / "Cancel"** khi hành động phá hủy dữ liệu, tốn tiền, hoặc không hoàn tác được.
- **"Để sau" / "Not now"** khi là lời mời, xin quyền, gợi ý (không có gì để hủy).
- Đúng: "Xóa ảnh?" → "Xóa | Hủy" / "Delete photo?" → "Delete | Cancel"; xin quyền → "Cho phép truy cập | Để sau" / "Allow access | Not now"
- Sai: "Xóa ảnh?" → "Có | Không" / "Yes | No"; xin quyền → "Cho phép | Hủy".

### <a id="g-008"></a>G-008 Lỗi: nói chuyện gì xảy ra + cách khắc phục
`lang: all`
Không đổ lỗi người dùng. Không để mã lỗi trần. Không dùng dấu chấm than trong thông báo lỗi.
- Đúng: "Không gửi được tin nhắn. Kiểm tra kết nối mạng rồi thử lại." / "Message not sent. Check your connection and try again."
- Sai: "Bạn đã nhập sai!" / "You entered it wrong!"; "Lỗi 500".

### <a id="g-009"></a>G-009 Empty state: vì sao trống + bước tiếp theo
`lang: all`
- Đúng: "Chưa có ảnh nào. Chụp hoặc tải ảnh lên để lưu ở đây." + nút "Tải ảnh lên" / "No photos yet. Take or upload photos to keep them here." + "Upload photos"
- Sai: "Không có dữ liệu" / "No data".

### <a id="g-010"></a>G-010 Ngắn gọn, mỗi câu một ý
`lang: all`
Giới hạn theo component (nút xem G-006):

| Component | Tiêu đề | Nội dung |
| --- | --- | --- |
| Hộp thoại, bottom-sheet, toast, banner | vi ≤ 50, en ≤ 40 | ≤ 2 câu; vi ≤ 140, en ≤ 120 |
| Thông báo đẩy | vi ≤ 50, en ≤ 40 | ≤ 2 câu; vi ≤ 120, en ≤ 110 (màn khóa cắt sau 2–3 dòng) |
| Lỗi tại chỗ, nhãn trạng thái | — | ≤ 2 câu; vi ≤ 120, en ≤ 110 |
| Empty state | vi ≤ 50, en ≤ 40 | 1 câu; vi ≤ 90, en ≤ 80 |
| Màn toàn màn hình (kết quả, giới thiệu) | vi ≤ 50, en ≤ 40 | ≤ 3 đoạn, mỗi đoạn ≤ 2 câu; vi ≤ 140, en ≤ 120 mỗi đoạn |

Có dữ liệu động (tên, số, thiết bị): đếm theo giá trị dài nhất. Tiêu đề vượt giới hạn vì dữ liệu động thì đưa dữ liệu xuống nội dung, không cắt bằng "…" (cắt tên dễ nhầm người).

Câu ngắn, chủ ngữ rõ, dạng chủ động thay vì bị động. Bỏ từ thừa ("vui lòng" lặp lại, "hiện tại", "của bạn" khi không cần).
- Đúng: "Đã lưu ảnh" / "Photo saved"
- Sai: "Ảnh của bạn hiện tại đã được lưu thành công vào thiết bị" / "Your photo has now been successfully saved to your device".

### <a id="g-011"></a>G-011 Nhất quán thuật ngữ và mẫu câu
`lang: all`
Mỗi khái niệm một từ, theo `products/{x}/glossary.md`. Không dùng từ trong cột "không dùng". Hai bản vi và en phải trỏ cùng một khái niệm. Cùng loại tình huống (lỗi, xác nhận, trạng thái trống…) dùng cùng một mẫu câu trong sản phẩm.
- Đúng: glossary ghi "ảnh / photo" → dùng nhất quán ở mọi màn.
- Sai: lúc "ảnh", lúc "hình", lúc "photo" trong bản vi của cùng sản phẩm. Ví dụ trong file nguyên tắc cũng không thắng glossary của sản phẩm.

### <a id="g-012"></a>G-012 Viết hoa kiểu câu
`lang: all`
Tiêu đề, nút, nhãn chỉ viết hoa chữ đầu và tên riêng. Không viết hoa mỗi chữ, không viết hoa toàn bộ để nhấn mạnh.
- Đúng: "Tạo nhóm mới" / "Create new group"
- Sai: "Tạo Nhóm Mới" / "Create New Group"; "XÓA NGAY".

### <a id="g-013"></a>G-013 Dấu câu tối giản
`lang: all`
Nút, nhãn, tiêu đề không có dấu chấm cuối (trừ tiêu đề dạng câu hỏi). Tối đa một dấu chấm than mỗi màn, chỉ cho tin vui.
- Đúng: "Đã gửi lời mời" / "Invite sent"
- Sai: "Đã gửi lời mời!!!" / "Invite sent!!!"

### <a id="g-014"></a>G-014 Tiếng Việt đầy đủ dấu, hạn chế trộn tiếng Anh
`lang: vi`
Luôn có dấu. Dùng từ Việt phổ biến khi có; giữ từ tiếng Anh chỉ khi glossary cho phép hoặc người dùng quen hơn (ví dụ "OTP", "QR").
- Đúng: "Đăng nhập", "Cài đặt"
- Sai: "Dang nhap", "Login vào tài khoản", "Setting".

### <a id="g-015"></a>G-015 Định dạng ngày, giờ, số, tiền
`lang: vi` — Ngày `14/12/2026`, giờ 24h `14:30`, số `1.000.000`, tiền `59.000 ₫`.
`lang: en` — Ngày `Dec 14, 2026`, giờ `2:30 PM`, số `1,000,000`, tiền theo đơn vị thật (`VND 59,000` hoặc `$2.49`).
- Sai: trộn định dạng, ví dụ `12/14/2026` trong bản vi, `59.000đ` trong bản en.

### <a id="g-016"></a>G-016 Chữ phải có chức năng, không cần thì không viết
`lang: all`
Mỗi đoạn chữ phục vụ ít nhất một việc: hướng dẫn, giải thích, tạo cấu trúc, hoặc tạo cá tính. Không viết để lấp chỗ trống. Giao diện đã rõ (icon quen thuộc, cấu trúc dễ hiểu) thì không thêm chữ. Mỗi màn có một việc chính, chữ làm rõ việc đó.
- Đúng: màn máy tính chỉ có phím số, không lời chào.
- Sai: "Chào mừng bạn đến với Máy tính!" / "Welcome to Calculator!"

### <a id="g-017"></a>G-017 Gợi ý cụ thể thay nhãn chung chung
`lang: all`
Placeholder, gợi ý, hướng dẫn cho ví dụ cụ thể để người dùng biết nên làm gì.
- Đúng: "Thử tìm 'phim hành động'" / "Try 'action movies'"
- Sai: "Tìm kiếm" / "Search" làm placeholder khi người dùng chưa biết tìm gì.

### <a id="g-018"></a>G-018 Mức cảnh báo tương xứng rủi ro thật
`lang: all`
Không phóng đại chuyện nhỏ, không xem nhẹ chuyện lớn. Thông tin thường dùng toast/nhãn; mất dữ liệu, mất tiền, bảo mật mới dùng hộp thoại cảnh báo.
- Đúng: lưu nháp thất bại khi còn bản cục bộ → toast "Chưa lưu được, sẽ thử lại khi có mạng" / "Not saved yet. We'll retry when you're online".
- Sai: hộp thoại đỏ "CẢNH BÁO" / "WARNING" cho việc đổi ảnh đại diện chưa xong.

### <a id="g-019"></a>G-019 Ý quan trọng nhất đứng đầu, nói điều người dùng quan tâm
`lang: all`
Đưa thông tin người dùng cần lên đầu câu. Ưu tiên thông tin có ý nghĩa với người dùng (cái gì, khi nào) hơn mã nội bộ.
- Đúng: "Sách 'Nhà giả kim' sẽ đến vào thứ Ba" / "'The Alchemist' arrives Tuesday"
- Sai: "Đơn hàng #CM992085 đã bắt đầu giao" / "Order #CM992085 has shipped"

### <a id="g-020"></a>G-020 Đọc đúng bối cảnh và cảm xúc
`lang: all`
Giọng điều chỉnh theo khoảnh khắc nhưng vẫn là một thương hiệu (giọng gốc ở `voice.md`). Thanh toán: chắc chắn, rõ ràng. Lỗi: trấn an + hướng xử lý, không đùa. Thành công: có thể nhẹ nhàng, vui hơn.
- Đúng: lỗi thanh toán "Chưa trừ tiền. Kiểm tra số dư rồi thử lại." / "You haven't been charged. Check your balance and try again."
- Sai: lỗi thanh toán "Úi, toang rồi 😅" / "Oops, that's awkward 😅"

### <a id="g-021"></a>G-021 Thông báo bảo mật có lối xử lý "không phải bạn"
`lang: all`
Thông báo về hoạt động trên tài khoản (đăng nhập mới, gửi mã xác thực, đổi mật khẩu, thêm thiết bị) nói việc gì, ở thiết bị / nơi nào, và người dùng làm gì **nếu không phải họ**. Hành động đó phải là hành vi thật của sản phẩm (G-005): chưa biết thì hỏi, không bịa. Mở rộng G-004, G-008, không ghi đè.
- Đúng: "Có yêu cầu đăng nhập trên iPhone 15. Nếu không phải bạn, hãy bỏ qua và đổi mật khẩu." / "Sign-in request from iPhone 15. If it wasn't you, ignore this and change your password."
- Sai: "Mã xác thực của bạn đã được gửi." / "Your verification code was sent." (không nói ở đâu, không nói nếu không phải mình).

### <a id="g-022"></a>G-022 Dữ liệu người dùng giữ nguyên ở cả hai bản
`lang: all`
Tên người, tên nhóm, lời nhắn và mọi nội dung người dùng tự nhập giữ đúng như người dùng đặt ở cả bản vi và en: không dịch, không bỏ dấu. Bản en chỉ viết phần chữ của sản phẩm quanh dữ liệu đó.
- Đúng: nhóm tên "Gia đình" → "Rời nhóm Gia đình?" / "Leave Gia đình?"; "Người nhận: Nguyễn Văn Lan" / "To: Nguyễn Văn Lan"
- Sai: "Leave Family?"; "To: Nguyen Van Lan"; dịch lời nhắn "Tiền ăn trưa" thành "Lunch money".

---

## Checklist tự kiểm trước khi xuất

- [ ] Người dùng biết phải làm gì tiếp theo?
- [ ] Thông tin đúng, không gây hiểu lầm? (G-002, G-005)
- [ ] Ý quan trọng nhất đứng đầu? (G-019)
- [ ] Cắt bớt được mà không mất ý không? (G-010, G-016)
- [ ] Đúng thuật ngữ và giọng sản phẩm? (G-011, `voice.md`)
- [ ] Ai cũng đọc và hiểu được, kể cả trình đọc màn hình? (G-001)
