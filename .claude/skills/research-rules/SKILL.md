---
name: research-rules
description: Research các sản phẩm tương tự (Mobbin, ảnh người dùng upload, web) để đề xuất nguyên tắc UX writing có dẫn chứng cho một sản phẩm, rồi cho người dùng duyệt từng nguyên tắc. Dùng khi người dùng nói "research nguyên tắc", "tìm nguyên tắc từ app tương tự", "duyệt nguyên tắc đề xuất" (hoặc nói "luật" thay cho "nguyên tắc"), hoặc đồng ý research sau setup-new-product.
---

# research-rules

Biến nguyên tắc cảm tính thành nguyên tắc có căn cứ. Đề xuất vào `products/{x}/research.md`; chỉ vào `rules.md` / `rules/domains/` sau khi người dùng duyệt.

Chỉ duyệt nguyên tắc đã đề xuất → nhảy tới bước 7, lấy các lần có cột "Còn chờ" > 0 trong bảng Tổng quan.

Lần research thứ `n` = dòng mới trong bảng Tổng quan. Ảnh của lần đó ở `products/{x}/research-images/lan-{n}-{yyyymmdd}/`.

## 1. Nhận ảnh

Hỏi ngay từ đầu, kể cả khi ảnh đã kèm lệnh: có ảnh chụp từ app tham chiếu không? Mobbin chủ yếu có luồng chính; ảnh người dùng bù các flow chỉ gặp khi dùng thật (lỗi, trường hợp hiếm). Người dùng paste thẳng vào chat là đủ.

- Ảnh chưa rõ thì hỏi: app nào, flow / màn nào.
- **Dữ liệu cá nhân** (tên, ảnh đại diện, số điện thoại, tin nhắn, bài đăng riêng): liệt kê từng vùng, hỏi có che không. Che → `blur` ngay sau `save`, mở ảnh xem lại. Không che → ghi ở "Phạm vi": "ảnh chưa che dữ liệu cá nhân, người dùng đồng ý".
- Tên ảnh `{app}-{flow}-{nn}-{tên-màn}.png`, kebab-case tiếng Anh không dấu. `{nn}` 2 chữ số theo thứ tự màn trong flow (không theo thứ tự paste). Ví dụ `discord-search-01-entry.png`.
- Mỗi ảnh chỉ một bản trong thư mục: nguyên khung, cao ≤720px, đã che (nếu muốn), có khung đỏ quanh bằng chứng (vẽ ở bước 6).

Lệnh (`S=.claude/skills/research-rules/images.py`, toạ độ `x,y,rộng,cao` theo tỉ lệ 0–1, gốc trên-trái, nhiều vùng được):

```
python3 $S save products/{x}/research-images/lan-{n}-{yyyymmdd} {tên-1} {tên-2} …   # N ảnh paste gần nhất, theo thứ tự paste
python3 $S blur {ảnh}.png 0.33,0.07,0.34,0.11 …                                     # che, ghi đè ảnh
python3 $S box  {ảnh}.png 0.06,0.57,0.41,0.08 …                                     # khung đỏ, chạy lại thì vẽ lại từ bản chưa khung
```

`save` báo không thấy ảnh → nhờ người dùng kéo file vào thư mục. `box` lần đầu mất ~30 giây.

`box` hoặc `save` lỗi vì thiếu `swift` / `sips` (máy không phải macOS hoặc chưa có Xcode Command Line Tools) → báo người dùng bằng lời dễ hiểu, đưa lệnh `xcode-select --install` để họ tự chạy, không tự cài. Trong lúc chờ vẫn research tiếp: ảnh giữ nguyên không khung, ghi "chưa vẽ khung" ở "Phạm vi".

## 2. Đọc sản phẩm

`products/{x}/profile.md`, `catalog.yaml` (domain, tính năng); `rules/general.md`, `rules/domains/{domain}.md`, `products/{x}/rules.md` (để không đề xuất trùng). Tính năng cần research chưa có trong catalog → đề xuất thêm, hỏi người dùng.

## 3. Chọn sản phẩm tham chiếu

3–5 sản phẩm từ mục "Competitor" của `profile.md`, ưu tiên **mạnh**. Competitor **yếu** chỉ để đối chiếu. Profile chưa có mục này → đề xuất danh sách mạnh/yếu kèm lý do, hỏi có ghi vào profile không. Mobbin ít app Việt → chọn app quốc tế cùng vai trò.

Người dùng xác nhận danh sách rồi mới research.

## 4. Thu bằng chứng

Theo từng tính năng cần research:

- **Mobbin:** tìm màn / flow theo chủ đề ("{app} delete chat confirmation"), dùng chế độ tìm sâu nếu có. Xem ảnh thật, không suy từ metadata. Ghi link màn.
- **Ảnh người dùng** ở bước 3.
- **Web:** guideline công khai, help center.

Mobbin chưa kết nối hoặc lỗi → **báo người dùng**, dựa vào ảnh; không lặng lẽ chỉ dùng web. Xem tool Mobbin bằng `/mcp`.

Ghi bằng chứng theo **mẫu cấu trúc** ("tiêu đề = động từ + đối tượng + ?, 3 từ"), không chép nguyên văn: agent đọc chữ trên ảnh có thể sai.

## 5. Rút nguyên tắc

- Chỉ đề xuất khi **≥ 2 sản phẩm làm giống nhau, trong đó ≥ 1 competitor mạnh**, hoặc có lý do rõ (accessibility, pháp lý). Còn lại ghi ở "Ghi chú" trong chi tiết lần research.
- Nguyên tắc phải kiểm tra được đúng/sai. Chỉ là cảm giác → đề xuất sửa `voice.md`.
- Rút từ app tiếng Anh → `lang: all` + cờ **chưa kiểm chứng với tiếng Việt**.
- Tầng: hợp mọi sản phẩm cùng domain → `domain`; chỉ hợp sản phẩm này → `product`.
- Ví dụ đúng/sai do agent tự viết cho sản phẩm x. **Không chép text trong ảnh hay copy nguyên văn của sản phẩm khác.**

## 6. Ghi `research.md` và vẽ khung

Vẽ khung (`box`) cho ảnh làm bằng chứng, mở xem lại. Ảnh không thành bằng chứng vẫn giữ, nêu ở "Ghi chú".

Mỗi lần research một mục riêng. Dòng mới của bảng Tổng quan chèn **lên đầu bảng** (ngay sau dòng `| --- |`). Mục `## Lần n` chèn **sau dòng cuối cùng của bảng**, trước mục lần cũ mới nhất; không chèn vào giữa bảng. Không sửa lần cũ, trừ trạng thái và kết luận.

- `R-xxx` đánh **liên tục giữa các lần**. Trùng chủ đề vẫn mở lần mới; nguyên tắc mới ghi `Bổ sung R-xxx` / `Thay thế R-xxx` ở dòng "Tầng", nguyên tắc cũ đổi trạng thái `thay bằng R-yyy`.
- ponytail: một file cho mọi lần. Vượt ~5 lần hoặc ~500 dòng → đề xuất tách `research/{yyyymmdd}-{chủ-đề}.md`, `research.md` làm index.

Viết ngắn, dễ hiểu cho người không rành kỹ thuật, nhưng không bỏ thông tin. Thứ tự trong mỗi lần: **kết luận → nguyên tắc đề xuất → căn cứ (thu gọn) → chi tiết lần research (thu gọn)**. Thẻ `<details>` để đóng mở; giữ dòng trống ngay sau `<summary>…</summary>` và trước `</details>`.

```markdown
## Tổng quan
| Lần | Ngày | Chủ đề | Đề xuất | Đã duyệt | Còn chờ |
| --- | --- | --- | --- | --- | --- |
| [2](#lan-2) | {dd/mm/yyyy} | {tính năng / flow} | R-005 → R-008 | 0 | 4 |

## <a id="lan-2"></a>Lần 2 — {dd/mm/yyyy} — {Chủ đề}

> **Kết luận:** {số nguyên tắc đề xuất, đã duyệt bao nhiêu}. {Một câu gom ý chính của các nguyên tắc. Không đề xuất nguyên tắc nào thì nói vì sao.}

### Nguyên tắc đề xuất

#### <a id="r-005"></a>R-005 {Tên nguyên tắc ngắn}
**Trạng thái:** đề xuất

{Nguyên tắc, 1–2 câu, kiểm tra được đúng/sai.}
- Đúng: "{vi}" / "{en}"
- Sai: {…}

<details><summary>Căn cứ</summary>

- Bằng chứng: {mô tả bằng lời mình + mẫu cấu trúc}
- Ảnh: `research-images/lan-{n}-{yyyymmdd}/{…}.png`
- Nguồn: Mobbin — {app} | ảnh người dùng — {app} | web — {link}
- Độ chắc: cao (≥3 app) | vừa (2 app) | thấp ({lý do vẫn đề xuất})
- Tầng: lĩnh vực ({domain}) | riêng {sản phẩm}; {bổ sung / thay cho nguyên tắc nào, nếu có}
- Áp cho: cả vi + en (chưa kiểm chứng với tiếng Việt) | chỉ vi | chỉ en

</details>

<details><summary>Chi tiết lần research</summary>

#### Phạm vi
- Tính năng: `{feature}` → {hành động}
- Nguồn: Mobbin ({nền tảng}) | ảnh người dùng ({số ảnh}, `research-images/lan-{n}-{yyyymmdd}/`) | web
- App tham chiếu chính (competitor mạnh): {…}. Phụ (yếu, ngoài danh sách): {…}.
- Màn đã xem: {app — màn: link hoặc tên ảnh}

#### Chưa tìm được
- {flow / trạng thái thiếu dữ liệu, cần nguồn gì}

#### Ghi chú (chỉ một app làm, chưa thành nguyên tắc)
- {…}

</details>
```

## 7. Duyệt

**UI mẫu nằm ngay trong form duyệt**, cạnh nút chọn, không tách ra trước.

- Có công cụ hiển thị HTML trong chat → dùng `approve.html` (cạnh file này): thay `{n}`, nhân thẻ `.r` mẫu thành một thẻ mỗi nguyên tắc theo thứ tự R-xxx. Mỗi thẻ: tên nguyên tắc; dòng phụ "Độ chắc · nguồn · lang"; mockup Đúng / Sai cạnh nhau (màn của sản phẩm x, copy vi); placeholder ô Sửa là một ví dụ sửa cụ thể. Giữ nguyên style và script (nút Duyệt / Sửa / Loại cao 32px nền nhạt theo màu, chọn thì đổ đặc; Sửa mở ô nhập; "Gửi kết quả" 44px nền đen, kiểm tra đủ rồi mới đưa kết quả vào ô chat).
- Không có → form chữ: mỗi nguyên tắc một câu hỏi Duyệt / Sửa / Loại, mockup vẽ bằng khung chữ đặt trong phần xem trước của lựa chọn (hoặc trong câu hỏi), kèm link Mobbin / tên ảnh.

Sau khi nhận kết quả:

- Duyệt / sửa → chép sang `products/{x}/rules.md` (`P-{MÃ}-xxx` kế tiếp) hoặc `rules/domains/{domain}.md` (`D-{DOMAIN}-xxx`). Tiêu đề có anchor `### <a id="p-zalo-003"></a>P-ZALO-003 Tên nguyên tắc`. Dòng nguồn: `Nguồn: [research.md R-xxx](research.md#r-xxx)` (product) hoặc `Nguồn: [research.md R-xxx](../../products/{x}/research.md#r-xxx)` (domain). Domain chưa có file → hỏi tạo.
- Dòng `**Trạng thái:**` của nguyên tắc trong `research.md`: `đã duyệt → {ID}`, `sửa → {ID}: {đã sửa gì}`, `loại: {lý do}`. `{ID}` là link tới nguyên tắc mới (ví dụ `[D-SOC-020](../../rules/domains/social.md#d-soc-020)`, `[P-ZALO-002](rules.md#p-zalo-002)`). Cập nhật "Kết luận" của lần đó và "Đã duyệt", "Còn chờ" trong Tổng quan.
