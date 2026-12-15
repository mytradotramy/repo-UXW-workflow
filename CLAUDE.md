# CLAUDE.md — bản đồ cho agent

File này chỉ chỉ đường. Không chứa nguyên tắc viết. Nguyên tắc nằm trong `rules/` và `products/{x}/rules.md`.

## 1. Định tuyến task

| Người dùng muốn | Gọi skill |
| --- | --- |
| Viết, sửa, rà copy cho một màn / component | `write-microcopy` |
| Setup sản phẩm đầu tiên, thêm sản phẩm mới, bổ sung thông tin sản phẩm | `setup-new-product` |
| Research sản phẩm tương tự, đề xuất nguyên tắc, duyệt nguyên tắc đề xuất | `research-rules` |
| Chạy eval, so trước/sau khi sửa nguyên tắc | Làm theo hướng dẫn đầu `evals.yaml` (không phải skill) |
| Cập nhật / build / xem platform | Chạy `python3 platform/build.py`, báo người dùng mở `platform/dist/index.html` |

Skill nằm ở `.claude/skills/{tên}/SKILL.md`. "Product" = sản phẩm thật (ví dụ Zalo), không phải workflow.

## 2. Quy tắc bắt buộc

1. **Chưa onboard thì không viết.** Sản phẩm chưa có `products/{x}/` hoặc thiếu trường bắt buộc trong `.claude/skills/setup-new-product/required-info.yaml` → dừng, chạy `setup-new-product`.
2. **Request thiếu thông tin thì hỏi bù**, đối chiếu `.claude/skills/write-microcopy/required-info.yaml`. Chỉ hỏi đúng mục thiếu.
3. **Luôn song ngữ vi + en.** Không hỏi ngôn ngữ đầu ra. Viết độc lập từng bản từ cùng ý định (transcreate), không dịch bản này sang bản kia.
4. **Luôn lưu** vào `outputs/{product}/{màn}.md` và **nêu ID các nguyên tắc đã áp dụng**.
5. **Không đọc `products/{x}/research.md` khi viết copy.** Đó là nguyên tắc đề xuất chưa duyệt, không được áp dụng.
6. Sau `setup-new-product`: hỏi có muốn chạy `research-rules` không. Không tự chạy.

## 3. Luồng đọc file khi viết copy cho sản phẩm X

1. `rules/general.md` — luôn đọc.
2. `rules/domains/{domain}.md` — nếu `products/X/profile.md` ghi domain đó và file tồn tại.
3. `products/X/profile.md`, `voice.md`, `glossary.md`, `rules.md`, `catalog.yaml` — luôn đọc.
4. Không đọc: `products/X/research.md`, `products/X/research-images/`, sản phẩm khác.

## 4. Gộp nguyên tắc

- Ưu tiên khi xung đột: **sản phẩm > domain > chung**.
- Nguyên tắc `[locked]` luôn thắng. Không tầng nào được ghi đè.
- Lọc theo thẻ `lang`: bản vi dùng `all` + `vi`, bản en dùng `all` + `en`.
- `voice.md`: phần "Tính cách" thắng phần "Cách thể hiện theo ngôn ngữ" khi mâu thuẫn.
- ID nguyên tắc: `G-xxx` chung, `D-{DOMAIN}-xxx` domain, `P-{SẢN PHẨM}-xxx` sản phẩm.

## 5. Bản đồ thư mục

| Đường dẫn | Chứa gì |
| --- | --- |
| `rules/general.md` | Nguyên tắc chung mọi sản phẩm |
| `rules/domains/` | Nguyên tắc theo domain. Chỉ tạo file khi có sản phẩm thuộc domain đó |
| `products/{x}/` | Mọi thứ chỉ của sản phẩm x (profile, voice, glossary, rules, catalog, research) |
| `.claude/skills/` | 3 skill: `setup-new-product`, `research-rules`, `write-microcopy` |
| `outputs/{x}/` | Copy đã viết, mỗi màn một file |
| `evals.yaml` | Màn mẫu + tiêu chí đạt. Sửa nguyên tắc thì so trước/sau bằng file này |
| `platform/` | Lớp xem, chỉ đọc. Chạy `python3 platform/build.py` sau khi thêm sản phẩm hoặc sửa nguyên tắc. Không sửa tay `platform/dist/` |
