# 05 · Kiểm tra

## Trước khi push

1. **Khung**: `python3 tools/build_site.py --check` → `cần cập nhật: 0`.
2. **CSS**: số `{` = số `}` trong `assets/yomi.css`.
3. **Liên kết nội bộ & #anchor**: với mọi trang trong `build_site.all_pages()`, mọi `href`/`src`/`data-href-*` tương đối phải trỏ tới tệp tồn tại, `#id` phải có trong trang đích (script mẫu: duyệt regex `(href|src|data-href-vi|data-href-en)="…"`, bỏ qua `http(s):`, `mailto:`, `data:`).
4. **Lỗi JavaScript + tràn ngang**: Playwright (máy cloud có `/usr/bin/google-chrome`, chặn `https://**` để chạy offline) mở cả 27 trang qua `file://`, bắt `pageerror`, kiểm tra `scrollWidth > innerWidth`.
5. **Hành vi ngôn ngữ**: trang bi bấm EN → `html[lang]=en`, tiêu đề đổi, liên kết YomiHub/Office đổi sang `en/`; trang pair bấm VI/EN chuyển tệp; menu điện thoại mở được ở 390 px.
6. **Ảnh chụp**: máy tính 1280 px + điện thoại 390 px, sáng + tối, ghép nhiều ảnh thành một bảng (PIL) để xem nhanh.
7. **Giữ nội dung**: so tập từ nội dung cũ/mới (bài học #23 ở tệp 04).

## Bản WordPress

1. Sau `wp_export.py`: không còn `var(--`, `color-mix`, `class=` trong `wp-export/**.html`.
2. Bọc tệp xuất trong `<html><body style="margin:0">…` rồi chụp màn hình (máy tính + điện thoại).
3. Liên kết: trong `wp-export`, ngoài trang Liên kết không được có `href="https://yomihub-project.github.io/…"` tới trang HTML (ảnh và `extensions.json` thì được).
4. Sau khi ghi lên WordPress: so số lần xuất hiện mỗi thuộc tính CSS giữa tệp gửi đi và `content.raw` đọc lại (`context=edit`) để biết WordPress lọc gì.
5. Mở vài trang công khai (`/`, `/game-mod/`, `/yomi-office-en/guide/`…) bằng trình duyệt, chụp màn hình; đếm liên kết `github.io` trong nội dung (chỉ `/yomi-project*/links/` được có – đó là danh bạ).
