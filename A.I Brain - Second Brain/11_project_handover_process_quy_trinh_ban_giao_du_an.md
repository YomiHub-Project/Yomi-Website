# 11 · Bàn giao dự án / bàn giao giữa các phiên

## Khi kết thúc một phiên (bắt buộc)

1. `build_site.py --check` sạch; nếu có sửa giao diện/nội dung thì đã chạy `wp_export.py`.
2. Commit + push (nếu chủ dự án yêu cầu) – ghi mã commit vào nhật ký.
3. Nếu WordPress được cập nhật: ghi số trang, ID mới (nếu có), thuộc tính bị lọc.
4. Thêm mục mới **ở đầu** `12_session log_…`: ngày, yêu cầu, đã làm, còn dở, việc tiếp theo.
5. Thêm bài học mới vào `04_…` (đánh số tiếp), cập nhật quy tắc mới vào `07_…`.
6. Báo chủ dự án những gì chưa làm được và vì sao.

## Khi bắt đầu một phiên

1. Đọc thư mục này theo thứ tự 00 → 12 (mục nhật ký mới nhất nằm đầu tệp 12).
2. `git pull` / `git log --oneline -5` / `git status` (repo trên máy: `D:\A.I Project\A.I Project - Yomi Website Project`).
3. Kiểm tra mục "Còn dở" của phiên trước.

## Bàn giao cho người mới

- Cho đọc README + tệp 00, 01, 02, 07.
- Quyền cần có: ghi vào repo `YomiHub-Project/Yomi-Website`, quản trị `yomihubproject.wordpress.com`.
- Không bàn giao mật khẩu qua repo hay thư mục này.
