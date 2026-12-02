# 07 · Quy tắc bắt buộc khi thực hiện

1. **Đọc thư mục A.I Brain trước, cập nhật nó khi xong** (tệp 04 + 12 tối thiểu).
2. **GitHub Pages ↔ GitHub Pages, WordPress ↔ WordPress.** Ngoại lệ duy nhất: trang *Liên kết* (danh bạ) liệt kê cả hai.
3. Bản WordPress của Tử Vi và Office không liên kết tới YomiHub (`NO_HUB`) cho tới khi chủ dự án đổi ý.
4. Không sửa tay vùng `yomi:*`; không thêm CSS riêng từng sản phẩm thành tệp mới – mọi thứ vào `assets/yomi.css`.
5. Giữ đủ nội dung cốt lõi: khi làm lại giao diện chỉ được đổi khung/kiểu, không xoá chữ.
6. Website phải đọc và chuyển trang được **khi tắt JavaScript**.
7. Không tải tài nguyên từ máy chủ ngoài (phông tự lưu trữ); ngoại lệ: GitHub Releases API.
8. WordPress: cập nhật theo ID, không tạo trùng; tạo trang mới thì ghi ID vào README và tệp 01. Thay đổi trang công khai cần chủ dự án đồng ý (đã đồng ý cho cập nhật/đăng trang Yomi ngày 02/12/2026).
9. Commit tiếng Việt, tác giả là chủ dự án, có dòng `Co-Authored-By` của AI; push lên `main` khi chủ dự án yêu cầu.
10. Không gửi nội dung lớn qua lời gọi công cụ – để máy tự chép tệp (tar, bundle, fetch từ GitHub Pages).
11. Script trình duyệt chạy lâu → chạy nền + đọc kết quả định kỳ (giới hạn 45 giây/lệnh).
12. Không đưa mật khẩu/khoá vào repo hay vào thư mục này.
13. Tệp chưa rõ nguồn trong repo (vd. thư mục người dùng tự thêm) → không xoá, không commit khi chưa được yêu cầu.
