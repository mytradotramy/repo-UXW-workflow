---
name: research-rules
description: Research các sản phẩm tương tự (Mobbin, ảnh người dùng upload, web) để đề xuất luật UX writing có dẫn chứng cho một sản phẩm, rồi cho người dùng duyệt từng luật. Dùng khi người dùng nói "research luật", "tìm luật từ app tương tự", "duyệt luật đề xuất", hoặc đồng ý research sau setup-new-product.
---

# research-rules

Biến luật cảm tính thành luật có căn cứ. Đề xuất vào `research.md`, chỉ vào `rules.md` / `rules/domains/` sau khi người dùng duyệt.

Chỉ duyệt luật đã đề xuất trước đó → nhảy thẳng tới bước 7, lấy các lần còn luật chờ từ cột "Còn chờ" trong bảng Tổng quan của `research.md`.

## 1. Nhận ảnh trước

Hỏi ngay từ đầu, kể cả khi ảnh đã đính kèm cùng lệnh: có ảnh chụp màn hình từ sản phẩm tham chiếu không? Mobbin chủ yếu có luồng chính, ảnh người dùng bổ sung các flow chỉ gặp khi dùng thật (lỗi, trường hợp hiếm).

Người dùng paste ảnh thẳng vào chat là đủ, agent tự lưu.

- Mỗi ảnh hỏi ngắn nếu chưa rõ: của sản phẩm nào, thuộc flow hoặc trạng thái nào.
- Ảnh lưu nguyên khung hình (không cắt), thu nhỏ còn cao tối đa 720px, giữ tỉ lệ.
- **Dữ liệu cá nhân:** xem từng ảnh. Còn thấy tên, ảnh đại diện, số điện thoại, nội dung tin nhắn hay bài đăng riêng → liệt kê từng vùng, hỏi người dùng có muốn che không.
  - Muốn che → `blur` các vùng đó ngay sau `save`, trước mọi bước khác. Mở ảnh xem lại, còn đọc được thì blur thêm.
  - Không muốn che → lưu nguyên, ghi ở "Phạm vi" của lần research: "ảnh chưa che dữ liệu cá nhân, người dùng đồng ý".
- Mỗi lần research một thư mục, số lần = dòng mới trong bảng Tổng quan của `research.md`:

  ```
  products/{x}/research-images/
    lan-{n}-{yyyymmdd}/
      {app}-{flow}-{nn}-{tên-màn}.png   một bản duy nhất: nguyên khung, cao ≤720px,
                                       đã che dữ liệu cá nhân nếu người dùng muốn, có khung đỏ quanh bằng chứng
  ```

  Tên ảnh: kebab-case, không dấu, tiếng Anh.
  - `{app}`: sản phẩm tham chiếu (`instagram`, `discord`).
  - `{flow}`: flow hoặc tính năng (`delete-message`, `search`).
  - `{nn}`: số thứ tự màn trong flow, 2 chữ số, theo thứ tự người dùng đi qua (không theo thứ tự paste).
  - `{tên-màn}`: màn hoặc trạng thái (`menu`, `confirm-sheet`, `results`, `empty`).
  - Ví dụ: `discord-search-01-entry.png`, `discord-search-02-results.png`.

- Lưu (N ảnh paste gần nhất, theo thứ tự paste):
  `python3 .claude/skills/research-rules/images.py save products/{x}/research-images/lan-{n}-{yyyymmdd} {tên-1} {tên-2} …`
  Script báo lỗi (không thấy ảnh) → nhờ người dùng kéo file vào thư mục đó.
- Che dữ liệu cá nhân (ghi đè lên ảnh, toạ độ như `box` bên dưới):
  `python3 .claude/skills/research-rules/images.py blur {ảnh}.png 0.33,0.07,0.34,0.11 0.42,0.19,0.57,0.05`
- Vẽ khung **sau bước 4**, khi đã biết vùng nào thành bằng chứng. Toạ độ là tỉ lệ 0–1 (x, y, rộng, cao, gốc trên-trái), một ảnh nhiều khung được:
  `python3 .claude/skills/research-rules/images.py box {ảnh}.png 0.06,0.57,0.41,0.08`
  Khung vẽ đè lên chính ảnh. Mở ảnh xem lại, khung lệch thì chạy lại với toạ độ mới: script vẽ lại từ bản chưa khung (giữ tạm ngoài repo), không chồng khung cũ. Lần đầu chạy mất ~30 giây, sau nhanh.
- Ảnh không dùng làm bằng chứng cho luật nào → vẫn giữ, ghi ở "Ghi chú" để lưu vết.

## 2. Đọc sản phẩm

Đọc `products/{x}/profile.md` và `catalog.yaml`: domain, tính năng, component cần luật. Đọc `rules/general.md`, `rules/domains/{domain}.md`, `products/{x}/rules.md` để không đề xuất trùng luật đã có.

## 3. Chọn sản phẩm tham chiếu

Lấy từ mục "Competitor" trong `profile.md`: chọn 3–5 sản phẩm, ưu tiên competitor **mạnh**. Competitor **yếu** chỉ để đối chiếu thêm: luật không được dựa riêng vào competitor yếu, và khi đếm "≥ 2 sản phẩm" ở bước 5 phải có ít nhất một competitor mạnh. Profile chưa có mục này → đề xuất danh sách mạnh/yếu kèm lý do, hỏi người dùng có muốn ghi vào profile không.

Người dùng xác nhận danh sách rồi mới research. Mobbin ít app Việt: với app Việt, chọn app quốc tế có vai trò tương đương.

## 4. Thu bằng chứng

Theo từng tính năng trong catalog:

- **Mobbin** (MCP): tìm flow và màn theo chủ đề, ví dụ "{app} delete chat confirmation". Dùng chế độ tìm sâu (lọc theo độ liên quan) nếu tool có, vì tìm nhanh hay trả màn lạc đề. Xem ảnh thật để đọc copy, không suy từ metadata. Ghi link Mobbin của màn để trích nguồn.
- **Ảnh người dùng** ở bước 1.
- **Web:** guideline công khai, help center của sản phẩm tham chiếu.

Mobbin chưa kết nối hoặc lỗi → **báo người dùng**, dựa vào ảnh người dùng cung cấp. Không lặng lẽ chuyển sang chỉ web search. Tool Mobbin hiện có xem bằng `/mcp`.

Agent đọc chữ trên ảnh có thể sai: ghi bằng chứng theo **mẫu cấu trúc** ("tiêu đề = động từ + đối tượng + ?, 3 từ"), không chép nguyên văn.

## 5. Rút luật

- Chỉ đề xuất khi **≥ 2 sản phẩm làm giống nhau**, hoặc có lý do rõ (accessibility, pháp lý). Chỉ một sản phẩm làm khác → ghi ở "Ghi chú", không thành luật.
- Luật phải kiểm tra được đúng/sai. Chỉ mô tả cảm giác → đề xuất sửa `voice.md`, không phải luật.
- Rút từ tham chiếu tiếng Anh → `lang: all` + cờ **chưa kiểm chứng với tiếng Việt**.
- Đề xuất tầng: dùng được cho mọi sản phẩm cùng domain → `domain`; chỉ hợp sản phẩm này → `product`.

## 6. Ghi `research.md`

Mỗi lần research là **một mục riêng**, thêm **lên trên** các lần cũ (ngay dưới bảng Tổng quan). Không sửa nội dung các lần cũ, trừ status.

- Mã `R-xxx` đánh **liên tục giữa các lần** (lần trước dừng ở R-004 thì lần này bắt đầu R-005), để `Nguồn: research.md R-xxx` luôn trỏ về một chỗ.
- Trùng chủ đề lần trước vẫn mở lần mới. Luật mới ghi `Bổ sung R-xxx` hoặc `Thay thế R-xxx`; luật bị thay thế đổi status thành `thay bằng R-yyy`.
- Thêm một dòng vào bảng Tổng quan, cột "Lần" link tới anchor của lần đó; cập nhật cột "Đã duyệt", "Còn chờ" sau bước 7.
- Tiêu đề lần research và luật có anchor: `<a id="lan-2"></a>`, `<a id="r-005"></a>`.
- ponytail: một file cho mọi lần research. Khi vượt ~5 lần hoặc ~500 dòng → báo người dùng, đề xuất tách thành `research/{yyyymmdd}-{chủ-đề}.md`, `research.md` giữ làm index.

```markdown
## Tổng quan
| Lần | Ngày | Chủ đề | Đề xuất | Đã duyệt | Còn chờ |
| --- | --- | --- | --- | --- | --- |
| [2](#lan-2) | {dd/mm/yyyy} | {tính năng / flow} | R-005 → R-008 | 0 | 4 |
| [1](#lan-1) | … | … | R-001 → R-004 | 4 | 0 |

## <a id="lan-2"></a>Lần 2 — {dd/mm/yyyy} — {Chủ đề}

### Phạm vi
- Tính năng: `{feature}` → {hành động}
- Nguồn: Mobbin ({nền tảng}) | ảnh người dùng ({số ảnh}, `research-images/lan-{n}-{yyyymmdd}/`) | web
- Mạnh: {…}. Yếu: {…}.
- Flow đã xem: {app — tên flow: link}

### Không tìm được
- {flow/trạng thái không có dữ liệu, cần nguồn gì để bổ sung}

### Luật đề xuất
#### <a id="r-005"></a>R-005 {Đề xuất ngắn}
- Mô tả: {luật, kèm ví dụ đúng/sai tự viết}
- Tầng đề xuất: product | domain
- lang: all (chưa kiểm chứng với tiếng Việt) | vi | en
- Bằng chứng: {mô tả flow bằng lời mình + mẫu cấu trúc}, ảnh: `research-images/lan-{n}-{yyyymmdd}/{…}.png`
- Nguồn: Mobbin — {app}, {flow} | web — {link} | ảnh người dùng
- Độ chắc: cao (≥3 sp) | vừa (2 sp) | thấp (lý do, không có mẫu lặp)
- Status: đề xuất

### Ghi chú (một sản phẩm làm, chưa thành luật)
- {…}
```

**Không chép text trong ảnh hay nguyên văn copy của sản phẩm khác.** Ví dụ đúng/sai do agent tự viết cho sản phẩm x.

## 7. Duyệt

**UI mẫu nằm ngay trong form duyệt**, không tách ra trước: người dùng không phải xem ở trên rồi nhớ để duyệt ở dưới.

Lựa chọn của mỗi luật: **Duyệt / Sửa / Loại**. Chọn Sửa thì hiện ô nhập nội dung muốn sửa (kể cả đổi `lang`, tách luật `vi`, đổi tầng). Luật có cờ chưa kiểm chứng tiếng Việt thì ghi cờ ở dòng phụ để người dùng thấy trước khi chọn.

**Cách chính — form vẽ được giao diện** (có công cụ hiển thị HTML trong chat):
- Một form cho cả lần research. Mỗi luật một thẻ, theo thứ tự R-xxx: tên luật, dòng phụ "Độ chắc · nguồn · lang", hai mockup **Đúng / Sai** đặt cạnh nhau (màn của sản phẩm x, copy vi), ngay dưới là 3 nút.
- 3 nút to (cao ~44px), chia đều chiều ngang, trông rõ là nút. Màu theo nghĩa, **luôn hiện** kể cả khi chưa chọn: Duyệt xanh lá, Sửa vàng, Loại đỏ: nền nhạt màu tương ứng + chữ màu, không viền. Nút đang chọn đổ đặc màu đó, chữ trắng. Màu gán bằng style trực tiếp có `!important`, vì style mặc định của nút trong khung chat sẽ đè màu đặt qua class. Ô nhập của Sửa có placeholder là một ví dụ sửa cụ thể.
- Cuối form nút "Gửi kết quả" to nhất, primary, nền đen chữ trắng, rộng hết form. Bấm thì kiểm tra: còn luật chưa chọn, hoặc chọn Sửa mà ô nhập trống → báo ngay tại form, không gửi. Đủ rồi thì đưa kết quả vào ô chat dạng `Kết quả duyệt Lần {n} — R-xxx: duyệt; R-yyy: sửa — {nội dung}; …` để người dùng bấm gửi.

**Cách dự phòng — form chữ** (không có công cụ hiển thị HTML): mỗi luật một câu hỏi, mỗi lựa chọn có phần xem trước chứa mockup khớp với lựa chọn đó (duyệt: màn đúng + dòng "Sai:"; loại: màn khi không có luật). Cuối mỗi preview ghi link Mobbin hoặc tên ảnh. Mockup vẽ bằng khung chữ (ASCII), ví dụ:

  ```
  ┌──────────────────────────┐
  │ 🔍 lan                   │
  │ Bạn bè                   │
  │  ○ Lan Nguyễn            │
  │ Tin nhắn (24)  Xem thêm  │
  │  ○ Minh: Mai gặp lan nhé │
  └──────────────────────────┘
  Sai: một danh sách trộn, không tiêu đề nhóm.
  Mobbin: LINE — kết quả chung
  ```

  Form chữ không có phần xem trước → đặt mockup trong nội dung câu hỏi. Mỗi lượt tối đa số câu form cho phép (thường 4), nhiều luật hơn thì chia lượt.

- Đã duyệt / sửa → chép sang `products/{x}/rules.md` (ID `P-{MÃ}-xxx` kế tiếp) hoặc `rules/domains/{domain}.md` (ID `D-{DOMAIN}-xxx`). Tiêu đề có anchor: `### <a id="p-zalo-003"></a>P-ZALO-003 Tên luật`. Ghi dòng nguồn có link tới luật gốc: `Nguồn: [research.md R-xxx](research.md#r-xxx)` trong `products/{x}/rules.md`, hoặc `Nguồn: [research.md R-xxx](../../products/{x}/research.md#r-xxx)` trong `rules/domains/`.
- Cập nhật status ngay tại luật trong `research.md`: `đã duyệt → P-ZALO-003`, `sửa → …`, `loại: {lý do}`. Cập nhật cột "Đã duyệt", "Còn chờ" trong bảng Tổng quan.
- Luật domain mà domain chưa có file → hỏi tạo file.
