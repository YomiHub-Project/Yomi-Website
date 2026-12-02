# 00 · ĐỌC TRƯỚC – A.I Brain (Second Brain) của Yomi-Website

> **BẮT BUỘC cho mọi phiên AI (Claude, Copilot, Gemini, Antigravity…) làm việc với repo này:**
> đọc **toàn bộ** thư mục này theo thứ tự `00 → 12` **trước khi** sửa bất kỳ tệp nào, và **cập nhật lại** khi kết thúc phiên.
> Quy tắc này cũng được ghi trong `CLAUDE.md` và `AGENTS.md` ở gốc repo.

## Repo này là gì

- Website tĩnh chính thức của hệ sinh thái **Yomi-Project**: YomiHub, Yomi-Tử Vi Ứng Dụng (Yomi-Applied Astrology), Yomi-Office Open Source, Yomi-Game Mod Launcher, cùng 2 trang chung *Giới thiệu* (`projects/`) và *Liên kết* (`links/`).
- GitHub: https://github.com/YomiHub-Project/Yomi-Website (nhánh `main`, GitHub Pages tự đăng khi push).
- Website: https://yomihub-project.github.io/Yomi-Website/
- Bản sao WordPress: https://yomihubproject.wordpress.com (38 trang, mẫu *Blank*, sinh từ GitHub Pages bằng `tools/wp_export.py`).
- Thư mục máy chủ sở hữu: `D:\A.I Project\A.I Project - Yomi Website Project` (Windows, có Git, Git Bash, GitHub Desktop, Cốc Cốc + Claude in Chrome).

## Thứ tự đọc

| Tệp | Nội dung |
|---|---|
| `01_architecture_kien_truc.md` | Kiến trúc website: khung chung, 2 chế độ ngôn ngữ, CSS/JS, WordPress |
| `02_procedure_quy_trinh.md` | Quy trình chuẩn: sửa nội dung → dựng khung → xuất WordPress → commit/push → cập nhật WordPress |
| `03_build_release_xay_dung_ban_phat_hanh.md` | Việc cần làm khi một ứng dụng ra bản mới |
| `04_technical_lesson_bai_hoc_ky_thuat.md` | **Bài học kỹ thuật & lỗi đã gặp** (đọc kỹ nhất) |
| `05_testing_kiem_tra.md` | Cách kiểm tra trước khi push / sau khi cập nhật WordPress |
| `06_tools_used_cong_cu_su_dung.md` | Công cụ, script, kết nối đã dùng |
| `07_performance_rules_cac_quy_tac_thuc_hien.md` | Các quy tắc bắt buộc khi thực hiện |
| `08_ai_session_tips_…` | Mẹo làm việc với phiên AI |
| `09_A.I._agent orchestration_…` | Khi nào chia việc cho tác nhân phụ |
| `10_project_directory_structure_…` | Cấu trúc thư mục |
| `11_project_handover_process_…` | Bàn giao giữa các phiên / người |
| `12_session log_…` | Nhật ký các phiên (thêm mục mới ở **đầu** danh sách) |

## Ba điều tuyệt đối nhớ

1. **Không sửa tay** các vùng `<!-- yomi:head/header/footer:start … end -->` trong trang HTML – sửa `tools/build_site.py` rồi chạy nó.
2. **GitHub Pages liên kết tới GitHub Pages; WordPress liên kết tới WordPress** (yêu cầu của chủ dự án, 02/12/2026).
3. Cập nhật WordPress = **sửa theo ID trang**, không tạo trang mới (trừ khi thêm sản phẩm mới, khi đó ghi ID vào README và tệp `01`).
