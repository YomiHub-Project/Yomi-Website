# Hướng dẫn bắt buộc cho tác nhân AI (Copilot, Gemini, Antigravity, Codex…) – Yomi-Website

**TRƯỚC KHI LÀM BẤT CỨ VIỆC GÌ** với repo này (đọc, sửa, commit, cập nhật WordPress):

1. Đọc **toàn bộ** thư mục [`A.I Brain - Second Brain/`](A.I%20Brain%20-%20Second%20Brain/) theo thứ tự `00 → 12`.
   Bắt đầu từ `A.I Brain - Second Brain/00_README_READ_FIRST_DOC_TRUOC.md`.
2. Tuân thủ quy tắc trong `07_performance_rules_cac_quy_tac_thuc_hien.md` và tránh lỗi đã ghi trong `04_technical_lesson_bai_hoc_ky_thuat.md`.

**KHI KẾT THÚC PHIÊN**: cập nhật thư mục đó theo `11_project_handover_process_quy_trinh_ban_giao_du_an.md`
(tối thiểu: thêm mục mới ở đầu `12_session log_nhat_ky_phien_lam_viec.md`, bài học mới vào `04_…`).

Tóm tắt nhanh (chi tiết trong thư mục trên):
- Không sửa tay vùng `<!-- yomi:head|header|footer:start … end -->`; sửa `tools/build_site.py` rồi chạy `python3 tools/build_site.py`.
- Giao diện chung: `assets/yomi.css`, `assets/yomi.js`. Bản WordPress: `python3 tools/wp_export.py` → `wp-export/`.
- GitHub Pages liên kết tới GitHub Pages; WordPress liên kết tới WordPress. Cập nhật WordPress theo ID trang, không tạo trùng.
- Trả lời chủ dự án bằng tiếng Việt.
