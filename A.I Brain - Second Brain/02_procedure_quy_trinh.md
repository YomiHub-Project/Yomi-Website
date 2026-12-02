# 02 · Quy trình chuẩn

## A. Sửa nội dung một trang

1. Sửa nội dung trong tệp HTML (giữa header và footer). Với trang **bi**, viết cả `<span class="vi-only">` và `<span class="en-only">`. Với trang **pair**, sửa cả tệp vi và tệp en.
2. Chạy `python3 tools/build_site.py` (không đổi gì nếu khung đã đúng) và `python3 tools/build_site.py --check` → phải báo `cần cập nhật: 0`.
3. Kiểm tra theo `05_testing_kiem_tra.md` (liên kết, lỗi JS, ảnh chụp máy tính + điện thoại, sáng + tối).
4. `python3 tools/wp_export.py` để xuất lại bản WordPress (cần `beautifulsoup4`, `soupsieve`).
5. Commit + push lên `main` (xem mục D).
6. Cập nhật WordPress (mục E).
7. Ghi nhật ký vào `12_session log_…` và bài học mới vào `04_…`.

## B. Đổi menu / tên trang / thêm trang

- Sửa `LABELS`, `PRODUCTS[...]['pages']`, `SWITCHER` trong `tools/build_site.py`.
- Trang mới: chép một trang cùng sản phẩm, giữ nguyên 3 cặp chú thích `yomi:*`, thay nội dung, thêm khoá trang vào cấu hình, chạy `build_site.py`.
- Nếu trang mới cần lên WordPress: thêm vào bảng `WP` trong `tools/wp_export.py`, tạo trang WordPress (mục E.3), ghi ID vào README + `01_…`.

## C. Đổi giao diện

- Chỉ sửa `assets/yomi.css`. Màu theo biến (`--accent`, `--surface`…); không viết màu cứng mới nếu đã có biến.
- Sau khi sửa: chạy lại `wp_export.py` vì bản WordPress lấy màu từ CSS này.
- Kiểm tra số `{` = số `}` (xem bài học #1 ở tệp 04).

## D. Commit và push

- Tác giả commit: `kiritokmn1403 <nguyentuankiet20011403@gmail.com>`, thêm dòng `Co-Authored-By:` của AI ở cuối thông điệp.
- Thông điệp commit tiếng Việt, dòng đầu ngắn gọn, phần thân liệt kê thay đổi.
- **Máy ảo Linux của Claude trên máy người dùng KHÔNG ra được GitHub** (proxy 403). Cách đã chạy được (02/12/2026):
  1. Commit trong repo trên máy (`device_bash`).
  2. `git bundle create x.bundle <commit-cũ>..main` → `device_stage_files` đưa lên máy cloud.
  3. Ở máy cloud: `add_repo` (access `push`) → `git clone --depth 1` → `git fetch x.bundle main:refs/heads/tmp` → `git push origin tmp:main`.
  4. Đồng bộ ngược nếu commit ở cloud: tạo bundle ở cloud → `device_commit_files` → `git fetch bundle …:refs/remotes/origin/main` → `git merge --ff-only origin/main`.
- Hoặc người dùng tự push bằng GitHub Desktop (Claude điều khiển GitHub Desktop **không được**, xem 04).

## E. Cập nhật WordPress

1. Đảm bảo `wp-export/` mới đã **lên GitHub Pages** (push xong, chờ 1–2 phút; kiểm tra bằng `fetch(...?t=Date.now())`).
2. Mở trình soạn thảo bất kỳ trang (vd. `https://yomihubproject.wordpress.com/wp-admin/post.php?post=4&action=edit`) bằng **Claude in Chrome** (Cốc Cốc của người dùng đã đăng nhập) hoặc trình duyệt tích hợp đã đăng nhập.
3. Chạy JS **chạy nền** (không `await` cả vòng lặp trong 1 lệnh – giới hạn 45 giây):
   ```js
   window.__up=[];(async()=>{ for (const [id,f] of M) {
     const c = await (await fetch(B+f+'?t='+Date.now(),{cache:'no-store'})).text();
     const r = await wp.apiFetch({path:'/wp/v2/pages/'+id, method:'POST', data:{content:c}});
     window.__up.push([id,r.status]); } window.__up.push('done'); })(); 'started'
   ```
   `B = 'https://yomihub-project.github.io/Yomi-Website/wp-export/'`, `M` = danh sách `[ID, tệp]` (bảng ở tệp 01). Sau đó đọc `window.__up` mỗi 30–40 giây.
4. Tạo trang mới (chỉ khi thêm sản phẩm): `wp.apiFetch({path:'/wp/v2/pages', method:'POST', data:{title, slug, parent, status:'draft', template:'template-blank', menu_order, comment_status:'closed', meta:{advanced_seo_description}}})`, rồi đổ nội dung và `status:'publish'`.
5. Xác minh: so thuộc tính CSS bị WordPress lọc (tệp 05), mở trang công khai chụp màn hình, đếm liên kết `github.io` trong nội dung (chỉ trang Liên kết được có).
