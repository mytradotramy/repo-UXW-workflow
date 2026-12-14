# Zalo — Research (luật đề xuất, chưa duyệt)

Không đọc file này khi viết copy.

## Tổng quan
| Lần | Ngày | Chủ đề | Đề xuất | Đã duyệt | Còn chờ |
| --- | --- | --- | --- | --- | --- |
| [5](#lan-5) | 14/12/2026 | Đặt tên gợi nhớ cho bạn bè | R-012 → R-013 | 0 | 2 |
| [4](#lan-4) | 14/12/2026 | Tìm kiếm trò chuyện | R-008 → R-011 | 4 | 0 |

## <a id="lan-5"></a>Lần 5 — 14/12/2026 — Đặt tên gợi nhớ cho bạn bè

### Phạm vi
- Tính năng: `chat-management` → đặt tên gợi nhớ (mới thêm vào catalog lần này)
- Nguồn: 3 ảnh người dùng (`research-images/lan-5-20261214/`, đã che tên, ảnh đại diện, ảnh chia sẻ, biệt danh đang gõ); Mobbin (iOS). Chưa dùng web search.
- Mạnh: Messenger (ảnh người dùng), WeChat. LINE, KakaoTalk: Mobbin chỉ có màn hồ sơ của chính mình.
- Màn đã xem:
  - Messenger — thông tin trò chuyện, danh sách biệt danh, hộp sửa biệt danh: `research-images/lan-5-20261214/messenger-nickname-01-chat-info.png`, `messenger-nickname-02-nickname-list.png`, `messenger-nickname-03-edit-dialog.png`
  - WeChat — hồ sơ bạn bè, màn đặt ghi chú, màn đặt tên: [1](https://mobbin.com/screens/de89a739-4115-4338-bd58-12bc73d9789c), [2](https://mobbin.com/screens/4a2ea2a3-336c-4504-94ad-6e295b7d276c), [3](https://mobbin.com/screens/f0eb5bcf-5759-4418-b966-0a5c798d63ea)

### Không tìm được
- Xóa tên gợi nhớ (quay về tên gốc); sau khi đặt, tên gốc còn hiện ở đâu. Cả hai app đều không có màn này.
- LINE, KakaoTalk: không có màn đổi tên bạn bè trên Mobbin. Cần ảnh chụp từ app thật.

### Luật đề xuất
#### <a id="r-012"></a>R-012 Nói rõ ai thấy tên gợi nhớ
- Mô tả: Nơi đặt tên gợi nhớ nói rõ ai thấy tên này và người kia có được báo không. Viết đúng hành vi thật của sản phẩm (G-005).
  - Đúng (Zalo, nếu chỉ mình bạn thấy): "Chỉ bạn thấy tên này. Lan không được thông báo." / "Only you can see this name. Lan won't be notified."
  - Sai: chỉ có ô nhập và nút "Lưu", người dùng không biết người kia có thấy tên mình đặt không.
- Tầng đề xuất: domain (social), mở rộng D-SOC-002 và D-SOC-003, không ghi đè
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: Messenger đặt ngay dưới tiêu đề hộp sửa một câu "tên người kia + sẽ chỉ thấy tên này + trong trò chuyện này" (nói ai thấy, thấy ở đâu). WeChat không nói. Ảnh: `research-images/lan-5-20261214/messenger-nickname-03-edit-dialog.png`
- Nguồn: ảnh người dùng — Messenger; Mobbin — WeChat (đối chiếu)
- Độ chắc: thấp (1 mạnh). Lý do thêm: quyền riêng tư (G-004), cùng tinh thần D-SOC-002, D-SOC-003.
- Cần xác nhận: tên gợi nhớ trên Zalo chỉ người đặt thấy, người kia không được báo?
- Status: đề xuất

#### <a id="r-013"></a>R-013 Chưa đặt tên gợi nhớ thì hiện nhãn hành động
- Mô tả: Chỗ hiện tên gợi nhớ mà chưa đặt thì hiện nhãn hành động "động từ + tên gợi nhớ", không để trống, không ghi "Chưa có".
  - Đúng: "Đặt tên gợi nhớ" / "Set nickname"
  - Sai: dòng trống; "Chưa có tên gợi nhớ" / "No nickname".
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: Messenger để dòng phụ "đặt + biệt danh" dưới tên mỗi người chưa có biệt danh. WeChat để dòng "tên ghi chú" có mũi tên ở hồ sơ bạn bè, bấm vào để đặt. Ảnh: `research-images/lan-5-20261214/messenger-nickname-02-nickname-list.png`
- Nguồn: ảnh người dùng — Messenger; Mobbin — WeChat
- Độ chắc: vừa (2 mạnh)
- Status: đề xuất

### Ghi chú (một sản phẩm làm, chưa thành luật)
- Thuật ngữ: Messenger gọi là "nickname", WeChat gọi là "tên ghi chú" (remark). Glossary Zalo chưa có mục này; cần chốt "tên gợi nhớ" / en.
- WeChat: nút "Xong" mờ cho tới khi tên thay đổi; ô nhập điền sẵn tên hiện tại, có nút xóa nhanh. Messenger: hộp thoại Hủy / Lưu, ô nhập có nút xóa nhanh. Khớp G-006, G-007.
- Messenger đặt lối vào "Biệt danh" ngay ở thông tin trò chuyện, cạnh Hồ sơ, Tìm kiếm, Tùy chỉnh (`messenger-nickname-01-chat-info.png`).
| [3](#lan-3) | 14/12/2026 | Xóa tin nhắn (chạy thử luồng ảnh) | — | 0 | 0 |
| [2](#lan-2) | 14/12/2026 | Xóa và thu hồi tin nhắn | R-005 → R-007 | 3 | 0 |
| [1](#lan-1) | 14/12/2026 | Thêm bạn bè vào nhóm | R-001 → R-004 | 4 | 0 |

## <a id="lan-4"></a>Lần 4 — 14/12/2026 — Tìm kiếm trò chuyện

### Phạm vi
- Tính năng: `search` (mới thêm vào catalog lần này) → tìm bạn bè, nhóm, tin nhắn
- Nguồn: Mobbin (iOS); 3 ảnh người dùng (`research-images/lan-4-20261214/`, đã che tên, ảnh đại diện, icon server, nội dung tin nhắn). Chưa dùng web search.
- Mạnh: Messenger, LINE, WeChat, KakaoTalk. Ngoài danh sách: Discord (ảnh người dùng).
- Màn đã xem:
  - Messenger — kết quả theo tab, nhóm người: [1](https://mobbin.com/screens/dcc8a67b-4098-42e2-bad7-1738235e343e), [2](https://mobbin.com/screens/1aa9da89-e485-4cb3-9d87-9bcbb7f11fa5)
  - LINE — kết quả chung, tìm trong trò chuyện, không có kết quả: [1](https://mobbin.com/screens/5b6f9869-e81e-4111-912c-4c208bd7ffa3), [2](https://mobbin.com/screens/f4757345-bae2-4637-8fe0-b2bccc9565fc), [3](https://mobbin.com/screens/780a37b4-7e05-44ea-8a9b-947adddc2ffb)
  - WeChat — trước khi gõ, kết quả theo nhóm, tìm tài khoản trên mạng: [1](https://mobbin.com/screens/3877d0b2-bd77-4275-811c-c83ed9b556b6), [2](https://mobbin.com/screens/a958d10e-18ad-4a38-8d09-305ec2b07d22), [3](https://mobbin.com/screens/d64d32ab-fb62-4fc3-8600-ca44d035e452)
  - KakaoTalk — kết quả chung và tab tin nhắn: [1](https://mobbin.com/screens/1e94bb10-7019-4fbd-924d-d5e889661dc5), [2](https://mobbin.com/screens/29ab1457-ee75-41cb-a1fe-2b8c0be1da3c)
  - Discord — ô tìm kiếm, kết quả theo tab có số, mở kết quả: `research-images/lan-4-20261214/discord-search-01-entry.png`, `discord-search-02-results.png`, `discord-search-03-open-result.png`

### Không tìm được
- Kết quả rỗng: chỉ LINE có trên Mobbin.
- Tìm theo số điện thoại (người chưa kết bạn), chặn tìm theo số do cài đặt quyền riêng tư. Cần ảnh chụp từ app thật.
- Chuyển qua lại kết quả khi tìm trong trò chuyện: chỉ LINE (bộ đếm "vị trí / tổng").

### Luật đề xuất
#### <a id="r-008"></a>R-008 Kết quả chia nhóm theo loại, tên nhóm là danh từ chỉ loại
- Mô tả: Kết quả tìm kiếm chung chia nhóm theo loại (bạn bè, nhóm, tin nhắn). Tên nhóm là danh từ chỉ loại, 1–2 từ; bản en dùng số nhiều. Nhóm dài thì chỉ hiện vài mục đầu kèm "Xem thêm".
  - Đúng: "Bạn bè", "Nhóm", "Tin nhắn" … "Xem thêm" / "Friends", "Groups", "Messages" … "See more"
  - Sai: một danh sách trộn lẫn không tiêu đề; "Kết quả liên quan đến bạn bè của bạn" / "Results related to your friends".
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: cả 4 app mạnh chia tab hoặc tiêu đề nhóm theo loại, tên nhóm 1–2 từ dạng danh từ. Messenger, KakaoTalk có "xem thêm" cuối nhóm. Discord cùng mẫu (tiêu đề nhóm là loại kênh, số nhiều), ảnh: `research-images/lan-4-20261214/discord-search-02-results.png`
- Nguồn: Mobbin — Messenger, LINE, WeChat, KakaoTalk; ảnh người dùng — Discord
- Độ chắc: cao (4 mạnh)
- Status: đã duyệt → D-SOC-016

#### <a id="r-009"></a>R-009 Khớp ngoài tên thì nói khớp ở đâu
- Mô tả: Kết quả hiện ra vì từ khóa khớp ở chỗ khác tên (thành viên trong nhóm, người trong ảnh) thì thêm một dòng phụ nói chỗ khớp, theo mẫu "nhãn ngắn + phần khớp".
  - Đúng: nhóm "Gia đình" kèm dòng "Có thành viên: Lan" / "Includes: Lan"
  - Sai: chỉ hiện "Gia đình", người dùng không hiểu vì sao nhóm này hiện ra.
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: WeChat ghi dòng phụ "bao gồm: + tên thành viên khớp" dưới nhóm chat. Messenger có dòng "ảnh có: + tên người" khi tìm tên một người.
- Nguồn: Mobbin — WeChat, Messenger
- Độ chắc: vừa (2 mạnh)
- Status: đã duyệt → D-SOC-017

#### <a id="r-010"></a>R-010 Tìm ngoài danh bạ: dòng hành động lặp lại từ khóa
- Mô tả: Ngoài kết quả trong danh bạ, có một dòng hành động để tìm người chưa kết bạn, theo mẫu "Tìm + loại định danh + từ khóa đang gõ". Không tự tìm ra người lạ khi người dùng chưa bấm.
  - Đúng: "Tìm số điện thoại 0901 234 567" / "Search phone number 0901 234 567"
  - Sai: "Tìm thêm" / "Search more" (không nói tìm gì, ở đâu).
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: LINE có dòng "tìm theo ID + từ khóa", WeChat có dòng "tìm tài khoản trên mạng: + từ khóa". Cả hai lặp từ khóa và đặt riêng dưới kết quả danh bạ.
- Nguồn: Mobbin — LINE, WeChat
- Độ chắc: vừa (2 mạnh)
- Status: đã duyệt → D-SOC-018

#### <a id="r-011"></a>R-011 Ghi số kết quả cạnh tên nhóm hoặc tab
- Mô tả: Mỗi nhóm hoặc tab kết quả ghi số kết quả ngay sau tên, để người dùng biết nên mở nhóm nào. Kết quả rất nhiều thì vẫn ghi số thật, không làm tròn mơ hồ.
  - Đúng: "Tin nhắn (24)" / "Messages (24)"
  - Sai: "Tin nhắn (nhiều)" / "Messages (lots)"; tab không có số khi các tab khác có.
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: LINE ghi số sau tiêu đề nhóm (danh từ + số). Discord ghi số trong ngoặc sau tên tab, ảnh: `research-images/lan-4-20261214/discord-search-02-results.png`
- Nguồn: Mobbin — LINE; ảnh người dùng — Discord
- Độ chắc: vừa (1 mạnh + 1 ngoài danh sách)
- Status: đã duyệt → D-SOC-019

### Ghi chú (một sản phẩm làm, chưa thành luật)
- Cả 4 app mạnh tô màu phần khớp từ khóa trong kết quả. Là định dạng hiển thị chung, không riêng social; cân nhắc đưa lên `rules/general.md` nếu muốn.
- LINE: kết quả rỗng gồm một câu báo không có kết quả + 2 gợi ý cách tìm lại. Khớp G-009, không cần luật mới.
- Ô tìm kiếm ghi chung chung "Tìm kiếm" ở WeChat, Discord (`discord-search-01-entry.png`). G-017 đã nói gợi ý cụ thể thay nhãn chung; không đổi.
- WeChat: trước khi gõ, hiện các lối tắt tìm theo loại (ngày, ảnh, file, link). Một sản phẩm.
- Discord: kết quả kênh có dòng phụ thời gian hoạt động tương đối. D-SOC-008 đã có.
- `discord-search-03-open-result.png`: màn mở kết quả, không dùng làm bằng chứng (không thấy vị trí khớp được đánh dấu). Giữ để lưu vết.

## <a id="lan-3"></a>Lần 3 — 14/12/2026 — Xóa tin nhắn (chạy thử luồng ảnh)

### Phạm vi
- Tính năng: `chat-management` → xóa tin nhắn
- Nguồn: 2 ảnh người dùng (`research-images/lan-3-20261214/`, đã che tên, ảnh đại diện, nội dung tin nhắn và bài đăng chia sẻ). Không dùng Mobbin, web theo yêu cầu người dùng (chạy thử luồng lưu ảnh).
- Mạnh: không. Ngoài danh sách: Instagram.
- Màn đã xem:
  - Instagram — menu tin nhắn nhận được: `research-images/lan-3-20261214/instagram-delete-message-01-menu.png`
  - Instagram — chọn nhiều tin, nút xóa ở đáy màn: `research-images/lan-3-20261214/instagram-delete-message-02-confirm-sheet.png`

### Không tìm được
- Không có competitor mạnh nào trong lần này, nên không đủ căn cứ đề xuất luật (cần ≥ 2 sản phẩm, có ít nhất một competitor mạnh).

### Luật đề xuất
Chưa có.

### Ghi chú (một sản phẩm làm, chưa thành luật)
- Củng cố D-SOC-001: nhãn xóa trong menu ghi rõ phạm vi theo mẫu "xóa + ở phía bạn", 3 từ. Trùng bằng chứng Instagram ở lần 2.
- Menu của tin **nhận được** chỉ có xóa ở phía mình, không có thu hồi. Đúng logic, không cần luật copy.
- Khi chọn nhiều tin, xác nhận xóa không có tiêu đề: chỉ một dòng giải thích và nút đỏ có số tin trong ngoặc. Không có tiêu đề để G-007 (nút lặp động từ của tiêu đề) áp vào; một sản phẩm, chưa thành luật.

## <a id="lan-2"></a>Lần 2 — 14/12/2026 — Xóa và thu hồi tin nhắn

### Phạm vi
- Tính năng: `chat-management` → xóa tin nhắn, thu hồi tin nhắn
- Nguồn: Mobbin (iOS), 2 ảnh người dùng upload (đã cắt bỏ tên, ảnh đại diện, nội dung tin nhắn). Chưa dùng web search.
- Mạnh: Messenger, LINE, WeChat. Yếu: Telegram, WhatsApp. Ngoài danh sách: Instagram (ảnh người dùng).
- Màn đã xem:
  - Messenger — chọn phạm vi xóa: [link](https://mobbin.com/screens/50be983c-b6b5-4812-b4cf-fc62f2dd5cea)
  - LINE — xác nhận thu hồi, dòng hệ thống sau thu hồi: [1](https://mobbin.com/screens/cad2b5d6-01d1-4f8d-83f8-5445f39d21b0), [2](https://mobbin.com/screens/748a0138-47eb-4542-9b0c-fdc1fb0d0010)
  - WeChat — xác nhận thu hồi, dòng hệ thống sau thu hồi: [1](https://mobbin.com/screens/b7beda2d-17fd-42e0-b7d3-4ce801854660), [2](https://mobbin.com/screens/48abcff2-5416-4edb-9297-8f373cdcb9ac)
  - Telegram — chọn phạm vi xóa: [link](https://mobbin.com/screens/16aecf36-84ad-482e-91d8-f82be420805a)
  - WhatsApp — menu tin nhắn, xóa nhiều tin: [1](https://mobbin.com/screens/1fdae439-54a4-4f89-bbe1-3e758775514e), [2](https://mobbin.com/screens/11ae6c12-5e25-4090-bbcc-b476f73aa3de)
  - Instagram — menu tin nhắn, nút xóa khi chọn nhiều tin: `research-images/lan-2-20261214/instagram-delete-message-01-menu.png`, `research-images/lan-2-20261214/instagram-delete-message-02-confirm-sheet.png` (chụp 14/12/2026)

### Không tìm được
- KakaoTalk: chưa tìm (giới hạn lượt Mobbin).
- Thông báo khi hết thời hạn thu hồi; thu hồi tin đã được trả lời hoặc chuyển tiếp; thu hồi trong nhóm lớn. Cần ảnh chụp từ app thật.

### Luật đề xuất
#### <a id="r-005"></a>R-005 Sau khi thu hồi, để dòng hệ thống thay cho tin
- Mô tả: Tin bị thu hồi không biến mất im lặng. Ở đúng vị trí đó hiện một dòng hệ thống theo mẫu: người thu hồi + "đã thu hồi một tin nhắn". Chính người dùng thì gọi là "Bạn". Không nhắc lại nội dung tin.
  - Đúng: "Bạn đã thu hồi một tin nhắn" / "You unsent a message"; "Lan đã thu hồi một tin nhắn" / "Lan unsent a message"
  - Sai: tin biến mất không để lại gì; "Tin nhắn đã bị xóa" / "Message deleted" (không nói ai, lẫn với xóa ở phía mình).
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: LINE, WeChat, Messenger đều để một dòng chữ xám giữa trò chuyện ở vị trí tin cũ, mẫu "chủ thể ngôi thứ hai + động từ quá khứ + một tin nhắn", 4–5 từ.
- Nguồn: Mobbin — LINE, WeChat, Messenger
- Độ chắc: cao (3 mạnh)
- Status: đã duyệt → D-SOC-014

#### <a id="r-006"></a>R-006 Kiểm chứng D-SOC-001: nhãn nút ghi rõ phạm vi xóa
- Mô tả: Bổ sung dẫn chứng cho D-SOC-001 (đang dựa vào thông lệ chung). Không đổi nội dung luật, đổi dòng nguồn sang research có dẫn chứng.
- Tầng đề xuất: domain (social), bổ sung D-SOC-001
- lang: all
- Bằng chứng: Messenger đặt hai lựa chọn xóa riêng, nhãn theo mẫu "động từ + cho + phạm vi". WhatsApp cùng mẫu và thêm số tin. Telegram ghi thẳng tên người kia vào nhãn phạm vi. Instagram (ảnh người dùng) dùng nhãn "xóa + ở phía bạn".
- Nguồn: Mobbin — Messenger, WhatsApp, Telegram; ảnh người dùng — Instagram
- Độ chắc: vừa (1 mạnh + 2 yếu + 1 ngoài danh sách)
- Status: đã duyệt → nguồn D-SOC-001

#### <a id="r-007"></a>R-007 Thu hồi không chắc chắn thì nói trước
- Mô tả: Thu hồi có giới hạn (thời hạn, phiên bản app của người nhận, người kia đã xem hoặc đã lưu) thì hộp xác nhận phải nói giới hạn đó trước khi người dùng bấm. Không ngầm hứa "thu hồi là mất hẳn" (G-005).
  - Đúng: "Thu hồi tin nhắn? Người nhận có thể đã xem tin này." / "Unsend message? They may have already seen it."
  - Sai: "Tin nhắn sẽ bị xóa với mọi người" khi không đảm bảo được.
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: LINE hiện hộp xác nhận trước khi thu hồi, nội dung nói tin có thể chưa bị gỡ ở một số người nhận tùy phiên bản app, rồi hỏi có tiếp tục không.
- Nguồn: Mobbin — LINE
- Độ chắc: thấp (1 mạnh). Lý do thêm: G-005 nói đúng sự thật.
- Đã xác nhận: Zalo chỉ thu hồi được trong 24 giờ sau khi gửi.
- Status: đã duyệt → D-SOC-015

### Ghi chú (một sản phẩm làm, chưa thành luật)
- WhatsApp ghi số tin trong tiêu đề và nhãn nút khi xóa nhiều tin. Instagram ghi số tin trong ngoặc ở nút. Chưa có competitor mạnh làm.
- Instagram báo ngay dưới nút xóa rằng tin vừa xóa vẫn được gửi kèm nếu trò chuyện bị báo cáo. Liên quan an toàn, đáng cân nhắc nếu Zalo cũng làm vậy.
- Thuật ngữ en: LINE, Instagram dùng "unsend"; WeChat dùng nghĩa "recall". Glossary Zalo đang ghi "recall [?]".
- WeChat, LINE: tiêu đề hỏi "Thu hồi…?", nút chính lặp động từ. Khớp G-007, không cần luật mới.

## <a id="lan-1"></a>Lần 1 — 14/12/2026 — Thêm bạn bè vào nhóm

### Phạm vi
- Tính năng: `groups` → thêm thành viên
- Nguồn: Mobbin (iOS). Không có ảnh người dùng upload. Chưa dùng web search.
- Mạnh: Messenger, LINE, WeChat, KakaoTalk. Yếu: Telegram, WhatsApp.
- Flow đã xem:
  - Messenger — Creating a group, Adding a friend: [1](https://mobbin.com/flows/a51b1aff-30b7-45fc-8557-f9ae7fd69a5a), [2](https://mobbin.com/flows/af4904a5-64e3-4d95-843c-23fc3087f831)
  - LINE — Starting a group chat: [link](https://mobbin.com/flows/16abb07b-bca8-45d9-9bf8-16a26dccf453)
  - WeChat — Creating a group chat, Starting a group chat: [1](https://mobbin.com/flows/95b4ee93-0435-4c4f-8af6-19c91220a96f), [2](https://mobbin.com/flows/5942de55-2400-4169-b1b2-026478c0c7cb)
  - KakaoTalk — Chat room options, Joining an Open Chat: [1](https://mobbin.com/flows/0972b36e-11dd-404b-9be2-ebf95d3eed28), [2](https://mobbin.com/flows/d4b1081f-62bb-4f3f-b645-4c690ae366b3)
  - Telegram — Group detail, Adding a member (gọi nhóm): [1](https://mobbin.com/flows/fdf247db-a130-4289-a9dd-201af454846c), [2](https://mobbin.com/flows/4bbaddf3-5bf2-44bc-b2f6-f62a4979d359)
  - WhatsApp — Adding a participant (gọi nhóm): [1](https://mobbin.com/flows/d3a74d04-e28c-4911-bf31-a4eecc89db8d)

### Không tìm được
- Flow thêm người vào nhóm *chat* của WhatsApp (Mobbin chỉ trả flow gọi nhóm); lỗi khi thêm (người dùng chặn mời, nhóm đầy); hộp xác nhận trước khi thêm. Các trạng thái này cần ảnh người dùng chụp từ app thật.

### Luật đề xuất
#### <a id="r-001"></a>R-001 Hiện số thành viên cạnh tên nhóm
- Mô tả: Ở đầu màn trò chuyện nhóm và màn thông tin nhóm, luôn hiện số thành viên. Zalo cần chọn một dạng cố định.
  - Đúng: "Gia đình · 5 thành viên" / "Family · 5 members"
  - Sai: chỉ hiện tên nhóm, người dùng phải mở danh sách để biết nhóm có bao nhiêu người.
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: LINE và WeChat đặt số trong ngoặc ngay sau tên nhóm ở thanh tiêu đề. KakaoTalk và Telegram để dòng phụ dưới tên nhóm theo mẫu "số + danh từ chỉ người".
- Nguồn: Mobbin — LINE (Starting a group chat), WeChat (Creating a group chat), KakaoTalk (Joining an Open Chat), Telegram (Group detail)
- Độ chắc: cao (3 mạnh + 1 yếu)
- Status: đã duyệt (kiểu dòng phụ "N thành viên") → D-SOC-012

#### <a id="r-002"></a>R-002 Phân biệt "mời" và "thêm"
- Mô tả: Người được thêm phải đồng ý mới vào nhóm thì dùng "mời / đã mời" và hiện trạng thái chờ riêng. Vào nhóm ngay thì dùng "thêm / đã thêm". Không gọi là "đã thêm" khi người đó chưa vào nhóm (G-005).
  - Đúng: "Đã mời Lan. Lan sẽ vào nhóm khi đồng ý." / "Invited Lan. They'll join once they accept."
  - Sai: "Đã thêm Lan vào nhóm" / "Lan added to the group" khi Lan chưa đồng ý.
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: LINE có cài đặt chọn giữa vào nhóm ngay và phải chấp nhận lời mời, kèm một câu giải thích hậu quả của từng lựa chọn. Telegram và WhatsApp hiện trạng thái "đã mời" riêng cho từng người, và đếm tách người đã vào với người được mời.
- Nguồn: Mobbin — LINE (Starting a group chat), Telegram (Adding a member), WhatsApp (Adding a participant)
- Độ chắc: vừa (1 mạnh + 2 yếu; Telegram, WhatsApp ở ngữ cảnh gọi nhóm)
- Đã xác nhận: tùy cài đặt, có người vào ngay, có người cần đồng ý.
- Status: đã duyệt → D-SOC-013

#### <a id="r-003"></a>R-003 Tin nhắn hệ thống nói rõ ai thêm ai
- Mô tả: Khi có người được thêm vào nhóm, trong trò chuyện hiện một dòng hệ thống: người thêm + hành động + người được thêm. Chính người dùng thì gọi là "Bạn". Mọi thành viên đều thấy ai đưa ai vào nhóm.
  - Đúng: "Bạn đã thêm Lan và Minh vào nhóm" / "You added Lan and Minh"
  - Sai: "Có thành viên mới" / "New member joined" (không nói ai thêm, ai được thêm).
- Tầng đề xuất: domain (social)
- lang: all (chưa kiểm chứng với tiếng Việt)
- Bằng chứng: WeChat hiện dòng hệ thống giữa trò chuyện theo mẫu "chủ thể ngôi thứ hai + động từ mời + danh sách tên + vào nhóm". WhatsApp hiện thông báo ngắn "tên + đã mời" khi thêm người vào cuộc gọi.
- Nguồn: Mobbin — WeChat (Creating a group chat), WhatsApp (Adding a participant)
- Độ chắc: thấp (1 mạnh + 1 yếu ở ngữ cảnh gọi). Lý do thêm: minh bạch, liên quan D-SOC-002 (nói rõ ai sẽ thấy).
- Status: đã duyệt → P-ZALO-002

#### <a id="r-004"></a>R-004 Thêm "thành viên" vào glossary (không phải luật)
- Mô tả: Đề xuất sửa `glossary.md`: thêm khái niệm "người trong nhóm" = **thành viên / member**, không dùng "người tham gia", "participant". Hành động: **thêm thành viên / add members**.
- Bằng chứng: KakaoTalk, LINE, Telegram, WhatsApp đều đặt dòng hành động thêm người lên đầu danh sách người trong nhóm, nhãn theo mẫu "động từ + danh từ chỉ người", 2 từ. Mỗi app dùng một danh từ cố định cho người trong nhóm.
- Nguồn: Mobbin — KakaoTalk (Chat room options), LINE, Telegram (Group detail), WhatsApp
- Độ chắc: cao
- Status: đã duyệt → glossary.md

### Ghi chú (một sản phẩm làm, chưa thành luật)
- WeChat ghi số người đã chọn trong nút hoàn tất ở màn chọn bạn bè. Messenger thì không. Chưa đủ mẫu.
- Messenger ghi rõ "(tùy chọn)" trong ô đặt tên nhóm. LINE tự điền tên nhóm từ tên thành viên. Chưa đủ mẫu.
- Telegram hiện danh sách tính năng của nhóm ngay sau khi tạo nhóm. Khác giọng tối giản của Zalo, không đề xuất.
