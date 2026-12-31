# 12 · Nhật ký phiên làm việc

> Mục mới nhất ở **đầu**. Mỗi mục: ngày · công cụ AI · yêu cầu · đã làm · commit · còn dở / tiếp theo.

---

## 2027-01-01 · Claude (Claude Code, máy chủ dự án) · Gói TV của YomiHub 0.7.6 đổi tên

**Yêu cầu của chủ dự án**: cập nhật Release mới với tên TV đúng là YomiHub.

**Đã làm**: `download.html`, `en/download.html`: liên kết, dung lượng, SHA-256 của ba APK Android TV và gói Samsung TV sang tệp `YomiHub-*`; tên hiển thị YumiHub đổi thành YomiHub ở các trang VI/EN. Giữ `YumiHub-SamsungTV-0.6.9.wgt` trong trang hướng dẫn vì đó là tên tệp thật của bản cũ.

**Còn dở**: chưa cập nhật các trang WordPress.

## 2026-12-11 · Claude (Claude Code, máy chủ dự án) · YomiHub 0.7.0 trên website

**Yêu cầu của chủ dự án**: phát hành YomiHub 0.7.0 theo quy trình 03, gồm link và SHA trên Yomi-Website.

**Đã làm** (commit `c4b513d`):
- `download.html`, `en/download.html`: 18 link sang `v0.7.0`; dung lượng và SHA-256 điền sẵn từ `output\0.7.0`, đối chiếu `digest` Release (19/19 khớp).
- `index.html`, `en/index.html`: mục "Có gì mới trong 0.7.0"; mục 0.6.9 chuyển thành lịch sử (`id="moi-069"`).
- `projects/index.html`, `links/index.html`: huy hiệu v0.7.0.
- `build_site.py --check` cho 35 trang, cần cập nhật 0. GitHub Pages đã lên (4 trang HTTP 200, không còn link v0.6.9).

**Còn dở**:
- WordPress chưa cập nhật 0.7.0. `wp_export.py hub` vẫn xuất menu trỏ `github.io/.../yomi-vpn` (bài học 28), nên không commit `wp-export/` và không ghi lên WordPress.
- Lần đầu tôi sửa trên bản clone cũ (0.6.7), xem bài học 29. Bản đó để ở nhánh cục bộ `bak-web070-tren-ban-cu`, có thể xoá.

---
## 2026-12-09 (chiều) · Claude (Claude Code, máy chủ dự án) + Google Antigravity · 4 trang Yomi-VPN

**Yêu cầu của chủ dự án**: "Tạo 4 trang web: Trang Chủ, Tải Xuống, Hướng Dẫn Sử Dụng, Chính Sách Quyền Riêng Tư, cả tiếng Anh lẫn tiếng Việt, rồi chuyển các trang web đó vào repo Yomi-Website"; sau đó "chia việc cho Google Antigravity mà làm".

**Đã làm** (nhánh `claude/project-thread-d374b9`):
- Sản phẩm mới `vpn` (chế độ pair) trong `tools/build_site.py`, thêm vào `SWITCHER`; màu `.p-vpn` (#4f46e5) trong `assets/yomi.css`; logo/favicon cắt tròn từ `Yomi-VPN/assets/icon/Yomi-VPN_512.png`.
- 8 trang `yomi-vpn/{index,download,guide,privacy}.html` + `en/`: nội dung theo README, Release v0.0.1 (13 tệp, dung lượng + SHA-256 theo digest Release) và `docs/privacy.html` của repo Yomi-VPN; nêu rõ hạn chế (Windows 7/x86 chưa hỗ trợ, proxy hệ thống có thể rò WebRTC, Smart App Control chặn Setup.exe, trình duyệt Android 6).
- Thẻ Yomi-VPN ở Giới thiệu, Liên kết (chỉ GitHub Pages + GitHub, không WordPress), README.
- Kiểm tra: `build_site.py --check` = 0; liên kết nội bộ + #neo OK; Playwright 1366/390px sáng/tối: không lỗi JS, không tràn ngang.
- Antigravity (đợt 3, /swarm): đối chiếu nội dung với app thật, soát giao diện và câu chữ; tóm tắt ở `audit/audit-0.0.1/antigravity/r3/SUMMARY_website_vpn.md` (thư mục Yomi-VPN trên máy chủ dự án).

**Còn dở**: chưa có trang WordPress cho Yomi-VPN (xem bài học 28); chờ chủ dự án duyệt PR rồi merge vào `main` để lên GitHub Pages.

---
## 2026-12-09 · Claude (Claude Code, máy chủ dự án) · YomiHub 0.6.9 trên website

**Yêu cầu của chủ dự án**: "Hãy chỉnh sửa nội dung của các trang web của ứng dụng trên GitHub" (sau khi phát hành YomiHub v0.6.9).

**Đã làm** (8 trang YomiHub, VI + EN cùng id):
- `download.html`, `en/download.html`: mọi liên kết sang `v0.6.9`; điền dung lượng + SHA-256 cho 18 tệp (đối chiếu digest của GitHub Release); thêm SHA-256 cho gói `.wgt` Samsung TV; ghi chú gỡ cài đặt Windows + giới hạn Windows 10/11 x64; liên kết `TECHNICAL_UPDATE_NOTES.md` (tệp thứ 19 của Release).
- `index.html`, `en/index.html`: mục "Có gì mới trong 0.6.9" (3 cải tiến Windows, 10 tính năng Samsung TV, 7 lỗi đã sửa – theo changelog 0.6.9); mục 0.6.7 chuyển thành lịch sử (`id="moi-067"`); thêm 2 thẻ tính năng Samsung TV và Windows; mô tả SEO sửa Tizen 4.0+ → 3.0+.
- `guide.html`, `en/guide.html`: cài Windows (thư mục mặc định, cài đè, giới hạn), mục mới **Gỡ cài đặt trên Windows** (`#go-cai-dat-windows`), Samsung TV thêm tính năng 0.6.9 và mục **Cài gói .wgt lên TV** (`#cai-wgt`).
- `privacy.html`, `en/privacy.html`: không đổi (URL cố định cho Google OAuth).

**Tiếp (08:05–08:20)**: chủ dự án đồng ý cài Python → cài Python 3.12, `build_site.py --check` = 0, `wp_export.py hub` xuất 8 trang (privacy không đổi), commit `b79cd06`, đã lên GitHub Pages.

**WordPress (08:21–08:30)**: chủ dự án đăng nhập WordPress.com trong Cốc Cốc và bật Claude in Chrome → ghi 8 trang ID 4–11 theo bước E tệp 02 (fetch `wp-export/` từ GitHub Pages + `wp.apiFetch`), cả 8 trả `publish`. Trang công khai `/`, `/tai-ve/`, `/huong-dan/`, `/chinh-sach-quyen-rieng-tu/`, `/en/`, `/en-download/`, `/en-guide/`, `/en-privacy/` đều HTTP 200, 6 trang có 0.6.9, không có liên kết `github.io` tới trang HTML. `content.raw` ngắn hơn tệp gửi 0,2–1,4 % (WordPress lọc thuộc tính, như các lần trước). Đã chụp `/`, `/tai-ve/`, `/en/`, `/en-guide/`.

---
## 2026-12-02 · Claude (Opus 5.5, Claude app + Claude Code) · Hợp nhất giao diện, WordPress, A.I Brain

**Yêu cầu của chủ dự án**
1. Clone repo về `D:\A.I Project\A.I Project - Yomi Website Project`.
2. Viết lại toàn bộ trang: đồng nhất giao diện, chuyển qua lại được, menu đầy đủ, giữ nội dung cốt lõi; sửa About và README.
3. Sửa script xuất WordPress; cập nhật toàn bộ WordPress; đưa Game Mod lên WordPress.
4. Quy tắc: GitHub ↔ GitHub, WordPress ↔ WordPress.
5. Ghi bài học vào thư mục A.I Brain, bắt buộc các phiên sau đọc, commit lên GitHub.

**Đã làm**
- Khung chung cho 27 trang: `assets/yomi.css`, `assets/yomi.js`, `tools/build_site.py`; thanh hệ sinh thái + menu trang + chân trang 6 cột; VI/EN thống nhất; sáng/tối; menu điện thoại. Gỡ 7 tệp CSS/JS cũ.
- Trang Liên kết thêm Game Mod (GitHub + WordPress); sửa "3 dự án" → "4 dự án"; Hướng dẫn Game Mod sửa 12 → 14 extension.
- README viết lại. GitHub "About" của repo đã cập nhật qua Claude in Chrome (API qua proxy bị chặn): mô tả Yomi-Project, Website → `https://yomihub-project.github.io/Yomi-Website/projects/` (trang Giới thiệu), 13 topics.
- `tools/wp_export.py` thay 4 script `wp_inline*.py`; xuất 38 trang.
- WordPress: cập nhật 28 trang cũ, tạo + đăng 10 trang Game Mod (ID 9172–9181), xác minh mọi trang chỉ liên kết WordPress (trừ danh bạ Liên kết).
- Thư mục `A.I Brain - Second Brain/` (13 tệp) + `CLAUDE.md`, `AGENTS.md`.

**Commit (main)**: `18f5966` hợp nhất giao diện · `19722d5` Game Mod lên WordPress · `95b0c77` sửa thuộc tính CSS bị WordPress lọc · (commit A.I Brain – xem `git log`).

**Còn dở / gợi ý tiếp theo**
- WordPress lọc `word-break` → URL dài có thể tràn ngang trên điện thoại (chưa có cách thay).
- Hỏi chủ dự án: có bỏ quy ước `NO_HUB` (Tử Vi/Office trên WordPress không liên kết YomiHub) không? Có bỏ ô GitHub Pages khỏi trang Liên kết bản WordPress không?
- Có thể thêm GitHub Actions chạy `build_site.py --check` khi push.
