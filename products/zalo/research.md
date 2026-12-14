# Zalo — Research (luật đề xuất, chưa duyệt)

Không đọc file này khi viết copy.

## Tổng quan
| Lần | Ngày | Chủ đề | Đề xuất | Đã duyệt | Còn chờ |
| --- | --- | --- | --- | --- | --- |
| [3](#lan-3) | 14/12/2026 | Xóa tin nhắn (chạy thử luồng ảnh) | — | 0 | 0 |
| [2](#lan-2) | 14/12/2026 | Xóa và thu hồi tin nhắn | R-005 → R-007 | 3 | 0 |
| [1](#lan-1) | 14/12/2026 | Thêm bạn bè vào nhóm | R-001 → R-004 | 4 | 0 |

## <a id="lan-3"></a>Lần 3 — 14/12/2026 — Xóa tin nhắn (chạy thử luồng ảnh)

### Phạm vi
- Tính năng: `chat-management` → xóa tin nhắn
- Nguồn: 2 ảnh người dùng (`research-images/lan-3-20261214/`, đã che tên, ảnh đại diện, nội dung tin nhắn và bài đăng chia sẻ). Không dùng Mobbin, web theo yêu cầu người dùng (chạy thử luồng lưu ảnh).
- Mạnh: không. Ngoài danh sách: Instagram.
- Màn đã xem:
  - Instagram — menu tin nhắn nhận được: `research-images/lan-3-20261214/instagram-delete-menu-1.png`
  - Instagram — chọn nhiều tin, nút xóa ở đáy màn: `research-images/lan-3-20261214/instagram-delete-sheet-2.png`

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
  - Instagram — menu tin nhắn, nút xóa khi chọn nhiều tin: `research-images/lan-2-20261214/instagram-delete-for-you-menu-2.png`, `research-images/lan-2-20261214/instagram-delete-for-you-sheet-1.png` (chụp 14/12/2026)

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
