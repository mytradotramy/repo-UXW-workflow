# Button — Xem video nặng chưa tải
Yêu cầu: viết nội dung hiển thị trong trường hợp user xem media trong trò chuyện ở dạng full screen, lướt tới video không được tự động download hay streaming vì nó thuộc loại file nặng, chỉ tải về khi user tự ấn. Ví dụ video đó nặng 45MB, và user cần hiểu nếu họ ấn để play đồng nghĩa với việc tải để view được trên Zalo, Zalo sẽ nặng thêm 45MB

Tính năng: messaging (màn media-viewer)

Trạng thái: default (video chưa tải), loading (đang tải)

Ý định: người dùng đang lướt ảnh, video trong trò chuyện thì gặp một video không phát ngay. Cần biết: video nặng bao nhiêu trước khi bấm xem. Đang tải thì thấy tiến độ và hủy được.

## Trạng thái chưa tải

### vi
Nút: icon Play
Nhãn: Kích cỡ: 45 MB
Nhãn trình đọc màn hình (nút): Xem video, kích cỡ 45 MB

### en
Button: Play icon
Label: Size: 45 MB
Screen reader label (button): Play video, size 45 MB

## Trạng thái đang tải

### vi
Hiển thị: vòng tiến độ, nút X ở giữa
Nhãn: Đang tải: 15/45 MB
Nhãn trình đọc màn hình (nút X): Hủy tải video

### en
Display: progress ring, X button in the center
Label: Loading: 15/45 MB
Screen reader label (X button): Stop loading video

Ghi chú:
- Theo lựa chọn của người dùng: chỉ nêu kích cỡ, không giải thích thêm; bấm Play thì đổi sang tiến độ tải.
- Có khoảng trắng giữa số và đơn vị ("45 MB", không phải "45MB") theo G-015 và cách viết số chuẩn.
- Bản en dùng "Loading" thay vì "Downloading": "Downloading" dễ hiểu là lưu về máy (album ảnh), trong khi video chỉ lưu trong Zalo. Bản vi giữ "Đang tải" theo lựa chọn của người dùng.
- Nút X không có chữ nên bắt buộc có nhãn cho trình đọc màn hình (G-001).
- `45`, `15` là dữ liệu động. Định dạng số theo G-015: vi `1,5 GB`, en `1.5 GB`. Khi tổng và phần đã tải khác đơn vị (vd 800 MB / 1,5 GB) cần thống nhất một đơn vị cho cả hai số; cần chốt với dev.
- Cảnh báo khi dùng dữ liệu di động là copy riêng, chưa viết.

## Nguyên tắc đã áp dụng
- [G-001](../../rules/general.md#g-001) [locked] Nút chỉ có icon phải có nhãn cho trình đọc màn hình.
- [G-002](../../rules/general.md#g-002) [locked] Kích cỡ hiện trước khi bấm, không giấu chi phí.
- [G-005](../../rules/general.md#g-005) [locked] Số dung lượng thật; bản en tránh "download" để không hiểu nhầm nơi lưu.
- [G-010](../../rules/general.md#g-010) Nhãn ngắn; vi 14 và 18 ký tự, en 11 và 17 ký tự.
- [G-012](../../rules/general.md#g-012) Viết hoa kiểu câu.
- [G-015](../../rules/general.md#g-015) Định dạng số và đơn vị theo từng ngôn ngữ.
- [G-016](../../rules/general.md#g-016) Chỉ giữ chữ cần thiết: kích cỡ và tiến độ.
- [G-018](../../rules/general.md#g-018) Nhãn tại chỗ, không dùng hộp thoại.
- [P-ZALO-001](../../products/zalo/rules.md#p-zalo-001) Không thuật ngữ kỹ thuật, đọc là hiểu.
- [P-ZALO-003](../../products/zalo/rules.md#p-zalo-003) Không gắn Zalo với hình ảnh tiêu cực; chỉ nêu kích cỡ video.
