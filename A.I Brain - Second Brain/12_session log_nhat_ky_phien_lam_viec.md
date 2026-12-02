# 12 · Nhật ký phiên làm việc

> Mục mới nhất ở **đầu**. Mỗi mục: ngày · công cụ AI · yêu cầu · đã làm · commit · còn dở / tiếp theo.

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
