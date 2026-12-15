# Nguyên tắc UXW theo domain: finance

Áp dụng cho sản phẩm có `domain: finance` trong `profile.md` (ví điện tử, ngân hàng số, thanh toán, cho vay, đầu tư). ID dạng `D-FIN-xxx`. Ghi đè được nguyên tắc chung thường, không ghi đè nguyên tắc `[locked]`.

Điểm chung của domain: copy luôn liên quan tới **tiền và sự chắc chắn**. Người dùng cần biết chính xác bao nhiêu tiền, đi đâu, đã xong chưa, và lấy lại được không. Một chữ mơ hồ có thể thành tiền mất hoặc chuyển nhầm.

Nguồn: thông lệ phổ biến của MoMo, ZaloPay, Alipay, GCash, Venmo, PayPal và các app ngân hàng số, chưa research có dẫn chứng từng nguyên tắc.

---

## Số tiền và người nhận

### <a id="d-fin-001"></a>D-FIN-001 Màn xác nhận có đủ số tiền, người nhận, nguồn tiền
`lang: all`
Trước khi chốt chuyển tiền hoặc thanh toán, màn xác nhận luôn hiện ba thứ: số tiền, người nhận (tên + định danh rút gọn theo D-FIN-003), nguồn tiền (ví, ngân hàng nào). Không gộp vào một câu hỏi. Mở rộng G-003, không ghi đè.
- Đúng: "Số tiền: 500.000 ₫ · Người nhận: Nguyễn Văn Lan, 090••••567 · Từ: Ví" / "Amount: VND 500,000 · To: Nguyễn Văn Lan, 090••••567 · From: Wallet"
- Sai: "Chuyển tiền cho Lan?" / "Send money to Lan?" + nút "OK".

### <a id="d-fin-002"></a>D-FIN-002 Số tiền ghi đủ, phí tách riêng
`lang: all`
Số tiền ghi đủ chữ số, đúng định dạng G-015, không viết tắt (K, tr, M). Có phí thì ghi phí một dòng riêng và có dòng tổng. Không có phí thì ghi "Miễn phí" / "Free", không bỏ trống. Mở rộng G-005, G-015, không ghi đè.
- Đúng: "Số tiền 1.200.000 ₫ · Phí Miễn phí · Tổng 1.200.000 ₫" / "Amount VND 1,200,000 · Fee Free · Total VND 1,200,000"
- Sai: "Chuyển 1,2tr" / "Send 1.2M"; phí cộng thẳng vào tổng mà không tách.

### <a id="d-fin-003"></a>D-FIN-003 Định danh tài khoản chỉ hiện phần cuối
`lang: all`
Số tài khoản, số thẻ chỉ hiện 4 số cuối, kèm tên ngân hàng để người dùng phân biệt. Số điện thoại người nhận che phần giữa. Không viết chung chung "tài khoản của bạn" khi người dùng có nhiều tài khoản. Mở rộng G-004, không ghi đè.
- Đúng: "Vietcombank •••• 6789"; "090••••567"
- Sai: "0071000123456789"; "Tài khoản ngân hàng của bạn" / "Your bank account" khi có hai tài khoản liên kết.

### <a id="d-fin-004"></a>D-FIN-004 Nút chốt giao dịch có động từ + số tiền
`lang: all`
Nút cuối cùng làm tiền đi (chuyển, thanh toán, rút, nạp) ghi động từ + số tiền. Mở rộng G-006, G-007, không ghi đè.
- Đúng: "Chuyển 500.000 ₫" / "Send VND 500,000"; "Thanh toán 85.000 ₫" / "Pay VND 85,000"
- Sai: "Xác nhận" / "Confirm"; "Tiếp tục" / "Continue"; "OK".

---

## Trạng thái giao dịch

### <a id="d-fin-005"></a>D-FIN-005 Ba trạng thái tách bạch: thành công, đang xử lý, thất bại
`lang: all`
Mỗi giao dịch chỉ ở một trong ba trạng thái, nhãn không lẫn nhau. Chưa có kết quả cuối thì là "đang xử lý", không dùng "thành công", "đã gửi", "hoàn tất". Mở rộng G-005, không ghi đè.
- Đúng: "Đang xử lý. Bạn sẽ nhận thông báo khi có kết quả." / "In progress. You'll get a notification when it's done."
- Sai: "Đã gửi yêu cầu thành công" / "Request sent successfully" khi ngân hàng chưa trả kết quả.

### <a id="d-fin-006"></a>D-FIN-006 Giao dịch thất bại: nói tiền đang ở đâu
`lang: all`
Lỗi giao dịch phải nói ngay tiền của người dùng: chưa bị trừ, hoặc đã trừ và sẽ hoàn khi nào, về đâu. Không dùng mã lỗi làm nội dung chính. Mở rộng G-008, không ghi đè.
- Đúng: "Chưa chuyển được tiền. Số dư của bạn chưa bị trừ." / "Money not sent. Your balance wasn't charged."; "Tiền sẽ được hoàn về ví trong 3 ngày làm việc." / "You'll get a refund to your wallet within 3 business days."
- Sai: "Giao dịch thất bại (mã lỗi 1006)" / "Transaction failed (error 1006)".

### <a id="d-fin-007"></a>D-FIN-007 Đang xử lý: nói thời gian chờ, không mời thử lại
`lang: all`
Giao dịch treo thì nói thời gian chờ thường gặp (số thật, G-005) và sẽ báo khi xong. Không đặt nút "Thử lại" và nhắc không tạo giao dịch mới, vì dễ trừ tiền hai lần.
- Đúng: "Giao dịch đang xử lý, thường xong trong 15 phút. Đừng chuyển lại để tránh bị trừ hai lần." / "This usually takes up to 15 minutes. Don't send again, or you may be charged twice."
- Sai: "Có lỗi xảy ra." / "Something went wrong." + nút "Thử lại" / "Try again".

---

## Bảo mật và lừa đảo

### <a id="d-fin-008"></a>D-FIN-008 Nơi có mã hoặc mật khẩu thì nhắc không chia sẻ
`lang: all`
Màn nhập mã xác thực, mật khẩu, SMS và thông báo chứa mã luôn có một câu: không đưa mã cho ai, kể cả nhân viên của sản phẩm. Mở rộng G-004, không ghi đè.
- Đúng: "Không đưa mã này cho ai, kể cả nhân viên hỗ trợ." / "Never share this code, not even with our support team."
- Sai: "Mã của bạn là 123456." / "Your code is 123456." không kèm lời nhắc.

### <a id="d-fin-009"></a>D-FIN-009 Cảnh báo lừa đảo nói dấu hiệu cụ thể, nút an toàn là nút chính
`lang: all`
Cảnh báo chỉ hiện khi có dấu hiệu thật (người nhận mới, số tiền lớn bất thường, người nhận bị báo cáo) và nói đúng dấu hiệu đó cùng việc nên làm. Nút an toàn (kiểm tra lại, hủy) là nút chính; nút tiếp tục trung tính, không mỉa mai (G-002). Mở rộng G-018, không ghi đè.
- Đúng: "Lần đầu bạn chuyển cho Trần Bình. Nếu người này nhắn qua mạng xã hội để xin tiền, hãy gọi xác minh trước." + "Kiểm tra lại" / "Vẫn chuyển" — "First time sending to Trần Bình. If they asked for money over social media, call them to check first." + "Review" / "Send anyway"
- Sai: "CẢNH BÁO: cẩn thận lừa đảo!" / "WARNING: beware of scams!" + "OK".

---

## Dữ liệu và thuật ngữ

### <a id="d-fin-010"></a>D-FIN-010 Xóa hoặc ẩn: nói giao dịch còn hay mất
`lang: all`
Xóa, ẩn dữ liệu (trò chuyện, thông báo, người nhận đã lưu, liên kết ngân hàng) phải nói giao dịch và lịch sử giao dịch có bị ảnh hưởng không. Người dùng sợ mất bằng chứng tiền đã chuyển. Mở rộng G-003, không ghi đè.
- Đúng: "Các giao dịch với Lan vẫn còn trong lịch sử giao dịch." / "Your transactions with Lan stay in your transaction history."
- Sai: "Mọi dữ liệu sẽ bị xóa." / "All data will be deleted." khi giao dịch vẫn còn.

### <a id="d-fin-011"></a>D-FIN-011 Thuật ngữ tài chính: dùng từ đời thường, thuật ngữ bắt buộc thì giải thích tại chỗ
`lang: all`
Ưu tiên từ đời thường. Thuật ngữ không thay được (lãi suất năm, hạn mức, phí trễ hạn) kèm giải thích ngắn hoặc nút thông tin ngay cạnh. Không dùng từ nghiệp vụ nội bộ (đối soát, ghi nợ, hạch toán).
- Đúng: "Hạn mức còn lại: 2.000.000 ₫ (số tiền bạn còn được chi trước, trả sau)" / "Available limit: VND 2,000,000 (what you can still spend now and pay later)"
- Sai: "Hạn mức tín dụng khả dụng sau đối soát" / "Available credit after reconciliation".
