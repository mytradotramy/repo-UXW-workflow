---
name: setup-new-product
description: Onboard một sản phẩm vào repo (sản phẩm đầu tiên hoặc thêm sản phẩm mới, hoặc bổ sung thông tin còn thiếu). Phỏng vấn người dùng theo phiếu rồi ghi vào products/{x}/. Dùng khi người dùng nói "setup sản phẩm", "thêm sản phẩm", "onboard", hoặc khi write-microcopy báo sản phẩm thiếu thông tin.
---

# setup-new-product

Làm cho repo "biết" một sản phẩm: tạo `products/{x}/` và điền đủ thông tin bắt buộc.

## 1. Tạo thư mục

- Tên thư mục: kebab-case, không dấu (ví dụ `zalo`, `momo`).
- Đã có `products/{x}/` → **không ghi đè**. Đối chiếu với `required-info.yaml`, chỉ hỏi mục còn thiếu (chế độ bổ sung).
- Chưa có → copy toàn bộ `template/` (cạnh file này) sang `products/{x}/`.

## 2. Thu thông tin có sẵn trước khi hỏi

Người dùng đưa link, tài liệu, ảnh → đọc trước, điền những gì rút được, rồi chỉ hỏi phần còn thiếu. Sản phẩm nổi tiếng mà người dùng không có tài liệu → được soạn nháp từ thông tin công khai, nhưng mọi mục nháp phải đưa người dùng xác nhận.

## 3. Phỏng vấn theo `required-info.yaml`

- Đi lần lượt theo file đích: profile → voice → glossary → rules → catalog.
- Mỗi lượt hỏi gom 2–4 câu cùng file. Có lựa chọn hợp lý thì đưa lựa chọn, đề xuất trước một phương án.
- Câu trả lời thiếu hoặc mơ hồ (ví dụ "giọng thân thiện") → hỏi bù cho cụ thể (thân thiện kiểu bạn bè hay kiểu nhân viên tư vấn? có dùng "nhé" không?).
- **Phần en:** người dùng không nói gì thì đề xuất từ tính cách chung, hỏi xác nhận. Không tự điền im lặng.
- Mục tùy chọn: hỏi một lần, người dùng bỏ qua thì để trống.

## 4. Ghi file

- Ghi đúng file theo ranh giới:
  - Kiểm tra được đúng/sai (độ dài, cách viết lỗi, định dạng) → `rules.md`, có ID `P-{MÃ}-xxx`, `lang`, ví dụ đúng/sai.
  - Chỉ mô tả cảm giác (thân mật, xưng hô, hài hước) → `voice.md`.
- `profile.md` chỉ giữ ý thể hiện tinh thần sản phẩm, bỏ chi tiết thừa. Ghi nguồn ở cuối.
- `rules.md`, `research.md` không có gì thì giữ dòng "Chưa có." để cấu trúc các sản phẩm giống nhau.
- Thuật ngữ chưa chắc thì gắn `[?]` trong glossary.

## 5. Domain

Domain đã có `rules/domains/{domain}.md` → bỏ qua bước này.

Domain mới → **soạn nháp bộ nguyên tắc domain** từ thông lệ chung của thị trường, cho người dùng duyệt rồi mới ghi file. Mẫu tham khảo: `rules/domains/social.md`.

1. **Xác định điểm chung của domain:** một câu nói copy trong domain này xoay quanh rủi ro gì (ví dụ social: ảnh hưởng tới người khác; tài chính: tiền và sự chắc chắn; doanh nghiệp: quyền hạn và dữ liệu tổ chức).
2. **Soạn 8–12 nguyên tắc**, chia 3–5 nhóm theo các vấn đề app trong domain nào cũng gặp. Dựa vào thông lệ của các sản phẩm dẫn đầu domain (kể cả competitor trong `profile.md`) và guideline công khai.
   - Chỉ nguyên tắc **riêng của domain**: không lặp `rules/general.md`. Liên quan nguyên tắc chung thì ghi "Mở rộng G-xxx, không ghi đè".
   - Không đưa nguyên tắc chỉ đúng cho sản phẩm đang onboard: nguyên tắc đó thuộc `products/{x}/rules.md`.
   - Mỗi nguyên tắc đủ định dạng: ID `D-{DOMAIN}-xxx`, anchor, `lang`, mô tả, ví dụ đúng/sai vi + en tự viết.
3. **Cho duyệt:** hiện danh sách theo nhóm, mỗi nguyên tắc một dòng (ID + tên + tóm tắt). Người dùng chọn duyệt tất cả, hoặc chỉ ra nguyên tắc cần sửa / loại. Nguyên tắc khó hình dung thì cho xem UI mẫu.
4. **Ghi file** chỉ các nguyên tắc đã duyệt, ID liên tục từ 001. Đầu file: phạm vi domain, câu điểm chung, và dòng nguồn: "thông lệ phổ biến của {các sản phẩm}, chưa research có dẫn chứng từng nguyên tắc".
5. Người dùng không muốn soạn nguyên tắc lúc này → tạo file chỉ có tiêu đề và dòng "Chưa có.".

Sau này `research-rules` kiểm chứng hoặc bổ sung nguyên tắc domain bằng dẫn chứng thật.

## 6. Kết thúc

1. Đối chiếu lại `products/{x}/` với `required-info.yaml`, báo: mục bắt buộc đã đủ chưa, mục nào còn nháp/`[?]`.
2. Hỏi có muốn chạy `research-rules` không. **Không tự chạy.**
