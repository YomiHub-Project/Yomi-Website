# 06 · Công cụ đã dùng

## Trong repo

| Công cụ | Việc |
|---|---|
| `tools/build_site.py` | Sinh head/header/footer cho 27 trang; `--check` cho CI |
| `tools/wp_export.py` | Xuất 38 trang WordPress vào `wp-export/` (cần `beautifulsoup4`, `soupsieve`); tham số `hub aa office gm yp` để xuất từng phần |
| `assets/yomi.css`, `assets/yomi.js` | Giao diện + khung chung |
| `game-mod/extensions.json` | Kho Extension (launcher đọc trực tiếp) |

Script cũ `tools/wp_inline*.py` đã bị thay bằng `wp_export.py` (02/12/2026).

## Môi trường AI (phiên Claude, 02/12/2026)

| Công cụ | Dùng cho | Ghi chú |
|---|---|---|
| Máy cloud (Linux) | Sửa tệp, chạy Python, Playwright + Chrome chụp màn hình, git clone/push | Mạng chỉ qua proxy: GitHub git được; `*.github.io`, Google… bị chặn |
| `device_bash` (máy ảo Linux trên máy người dùng) | Git trong thư mục repo thật | Không ra mạng GitHub; cần quyền xoá |
| `device_stage_files` / `device_commit_files` | Chuyển tệp máy người dùng ↔ cloud | Tệp lớn: gói tar / git bundle |
| `add_repo` (access `push`) | Cho phép cloud push lên `YomiHub-Project/Yomi-Website` | Clone `--depth 1`, push `-c push.negotiate=true` |
| Claude in Chrome (trên Cốc Cốc) | Thao tác WordPress với phiên đăng nhập của người dùng | Tốt nhất cho WordPress |
| Trình duyệt tích hợp (Claude desktop) | Xem GitHub Pages, chạy JS | Chưa đăng nhập WordPress |
| Kết nối WordPress.com (MCP) | Liệt kê trang, đọc ID/trạng thái | Không hợp để gửi nội dung lớn |
| Computer use | Ứng dụng desktop | Không thao tác được GitHub Desktop; trình duyệt chỉ xem |

## Trên máy người dùng

Windows; Git, Git Bash, GitHub Desktop 3.7.1, Cốc Cốc (có Claude in Chrome), Chrome, Edge, VS Code/Antigravity.

## Python trên máy chủ dự án (từ 09/12/2026)

- Python 3.12.10 (cài bằng `winget install Python.Python.3.12 --scope user`, chủ dự án đồng ý) tại `%LOCALAPPDATA%\Programs\Python\Python312\python.exe`; đã cài `beautifulsoup4` + `soupsieve` (`pip --user`).
- Lệnh `python` trong PATH có thể vẫn trỏ lối tắt Microsoft Store → gọi đường dẫn đầy đủ, đặt `PYTHONIOENCODING=utf-8` khi chạy `build_site.py` / `wp_export.py`.
