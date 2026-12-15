---
name: write-microcopy
description: Viết UX copy song ngữ vi + en cho một màn hình hoặc component của một sản phẩm đã onboard. Dùng khi người dùng nhờ viết, sửa, rà copy, microcopy, nút, lỗi, hộp thoại, empty state, toast, thông báo cho một sản phẩm.
---

# write-microcopy

Viết copy cho một màn, đúng nguyên tắc ba tầng, xuất vi + en, lưu vào `outputs/`.

## 1. Xác định sản phẩm, kiểm tra đã onboard

- Request không nêu sản phẩm và `products/` có nhiều hơn một sản phẩm → hỏi sản phẩm nào.
- Chưa có `products/{x}/`, hoặc thiếu trường bắt buộc theo `.claude/skills/setup-new-product/required-info.yaml` → **dừng, không viết**. Báo thiếu gì, chuyển sang skill `setup-new-product`.

## 2. Hỏi bù thông tin thiếu

Đối chiếu request với `required-info.yaml` cạnh file này. Lựa chọn cho tính năng, màn hình, component, trạng thái lấy từ `products/{x}/catalog.yaml`.

- Chỉ hỏi mục **bắt buộc** còn thiếu, gom vào một lượt hỏi, đưa lựa chọn từ catalog.
- Suy ra được chắc chắn từ request thì không hỏi (ví dụ "hộp thoại xác nhận xóa" → component `dialog`, trạng thái `confirm`).
- Hành vi sản phẩm mà copy phải nói (hậu quả, phạm vi, hoàn tác được không, thời hạn): xem `behavior` của tính năng trong `catalog.yaml` trước. Chưa có → hỏi, **không đoán** (G-005), rồi đề xuất ghi câu trả lời vào `behavior`.
- Tính năng/màn không có trong catalog → hỏi xác nhận, rồi đề xuất thêm vào `catalog.yaml`.

## 3. Nạp nguyên tắc

Theo thứ tự, chỉ đọc đúng các file này:

1. `rules/general.md`
2. `rules/domains/{domain}.md` — domain lấy từ `profile.md`, chỉ đọc nếu file tồn tại.
3. `products/{x}/profile.md`, `voice.md`, `glossary.md`, `rules.md`, `catalog.yaml`.

**Không đọc** `products/{x}/research.md`, `research-images/`, hay sản phẩm khác.

Gộp: sản phẩm > domain > chung. `[locked]` luôn thắng. Lọc theo `lang`: bản vi dùng `all` + `vi`, bản en dùng `all` + `en`. Lấy giới hạn độ dài theo đúng ngôn ngữ.

## 4. Viết (transcreate)

- Trước khi viết, ghi một câu **ý định**: người dùng đang ở đâu, cảm thấy gì, cần biết gì, làm gì tiếp.
- Viết bản vi từ ý định. Viết bản en **độc lập** từ cùng ý định. Không dịch bản này sang bản kia.
- Bản en phải dùng được ngay, tự nhiên như người bản ngữ viết, vẫn đúng `voice.md`.

## 5. Tự kiểm

Chạy checklist cuối `rules/general.md` cho từng bản, cộng:

- [ ] Không vi phạm nguyên tắc `[locked]` nào.
- [ ] Đúng giới hạn độ dài của từng ngôn ngữ (đếm ký tự).
- [ ] Đúng glossary ở cả hai bản, không dùng từ cột "không dùng".
- [ ] Đúng xưng hô và "Tuyệt đối không" trong `voice.md`.
- [ ] Hai bản khớp ý, cùng hậu quả, cùng cảm giác thương hiệu.

Trượt mục nào thì sửa rồi kiểm lại. Không xuất bản trượt.

## 6. Lưu và báo

Lưu `outputs/{x}/{component}-{nội-dung}.md`: component trước, rồi nội dung; kebab-case, tiếng Việt không dấu (ví dụ `dialog-xoa-tro-chuyen.md`). File đã có thì hỏi ghi đè hay tạo bản mới.

Nguyên tắc đã áp dụng ghi thành link tới anchor của nguyên tắc (`#` + ID viết thường), đường dẫn tương đối từ `outputs/{x}/`:
- chung: `../../rules/general.md#g-003`
- domain: `../../rules/domains/{domain}.md#d-soc-001`
- sản phẩm: `../../products/{x}/rules.md#p-zalo-001`

```markdown
# {Component} — {Nội dung}
Yêu cầu: {câu người dùng gõ, chép nguyên văn; nhiều lượt thì lấy câu đầu}

Tính năng: {feature}

Trạng thái: {state}

## vi
Tiêu đề: …
Nội dung: …
Nút: … | …

## en
Title: …
Body: …
Buttons: … | …

Ghi chú: (khác cấu trúc có chủ đích, nguyên tắc bị phá có lý do, giả định cần xác nhận)

## Nguyên tắc đã áp dụng
- [G-003](../../rules/general.md#g-003) [locked] {tóm tắt nguyên tắc 1 dòng, kèm giới hạn số nếu có}.
- [P-ZALO-001](../../products/zalo/rules.md#p-zalo-001) {tóm tắt}.
```

Chỉ ghi các trường component có. Trong chat chỉ hiện: copy vi + en, link file, ghi chú. Không liệt kê nguyên tắc, không đếm ký tự (đã có trong file).
