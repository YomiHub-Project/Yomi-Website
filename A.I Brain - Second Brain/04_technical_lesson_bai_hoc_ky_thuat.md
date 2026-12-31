# 04 · Bài học kỹ thuật (đọc kỹ)

Mỗi mục: **Hiện tượng → Nguyên nhân → Cách xử lý / phòng tránh**. Thêm bài học mới ở cuối, ghi ngày.

## CSS & giao diện

1. **Toàn bộ trang mất CSS, chữ Times New Roman** (02/12/2026) → khi ghép phần `@font-face` cắt từ tệp cũ, khối cuối thiếu `}` nên mọi quy tắc phía sau bị nuốt. → Sau khi ghép/sửa CSS, đếm `{` và `}` (`python3 -c "s=open('assets/yomi.css').read();print(s.count('{'),s.count('}'))"`) và chụp màn hình kiểm tra.
2. **Trùng tên class giữa các sản phẩm** (`.dl-group` là thẻ ở YomiHub nhưng là tiêu đề ở Tử Vi/Game Mod; `.toc`, `.dl`, `.steps`, `.note`…) → khi gộp CSS phải đặt phạm vi `.p-hub …`, `.p-aa …`, `.p-office …`.
3. Hero cũ của YomiHub và Yomi-Project nằm **trong `<header>`** – khi đổi khung phải tách ra đưa vào nội dung (`hero-index` → `section.hero.hero-split`, `hero-compact` → `section.page-head.page-head-icon`, `yp-hero` → `section.hero`).
4. Trang chính sách/tác giả của Tử Vi & Game Mod để `<h1>` trong `.policy-container` → đã đưa ra `.page-head` cho đồng nhất.
5. Huy hiệu (`.hero-badge`) dài bị xuống dòng trên điện thoại → dùng `border-radius: 14px` thay vì 999px ở màn hẹp; `.platform-item` dùng `inline-block` để chữ không vỡ cột.

## WordPress.com

6. **Không chạy JavaScript, không nạp CSS, lọc thẻ `<style>`** → mọi thứ phải nội tuyến; nội dung do JS dựng (Kho Extension, mục lục hướng dẫn, trạng thái bản phát hành) phải dựng sẵn hoặc bỏ.
7. **kses lọc các thuộc tính trong `style=""`**: `overflow-x`, `overflow-y`, `overflow-wrap`, `word-break`, `list-style`, `counter-reset`, `counter-increment`, `background-clip`/`-webkit-text-fill-color` (chữ gradient). → `wp_export.py` đổi `overflow-x`→`overflow`, `list-style:none`→`list-style-type:none`; số bước `.steps` viết sẵn bằng `<span>`; không dùng chữ gradient. `word-break` không thay được → URL rất dài có thể tràn ngang trên điện thoại.
8. `color-mix()` và `var()` không được tính trên WordPress → `wp_export.py` tự tính ra màu hex/rgba.
9. Không có `@media` → bố cục WordPress là bản máy tính + lưới `repeat(auto-fit, minmax(min(Npx,100%),1fr))` để tự co giãn; thêm `flex-wrap` cho thanh menu.
10. **Gửi nội dung lớn (50–350 KB/trang) qua công cụ MCP WordPress là không khả thi** → để trình duyệt (đã đăng nhập) tự `fetch` tệp từ GitHub Pages (CORS `*`) rồi `wp.apiFetch` ghi vào trang. Nội dung không đi qua AI.
11. Cập nhật trang WordPress tạo **revision**, nên có thể hoàn tác trong trình soạn thảo nếu lỡ ghi sai.

## Trình duyệt & điều khiển máy

12. `javascript_tool` (Claude in Chrome) **hết giờ sau 45 giây** dù script vẫn chạy tiếp trong trang → luôn chạy vòng lặp dài ở chế độ nền, ghi kết quả vào `window.__xxx`, rồi đọc lại định kỳ. Trước khi chạy lại, kiểm tra trang đã được sửa chưa (tránh ghi 2 lần).
13. **Trình duyệt tích hợp của Claude desktop không có phiên đăng nhập WordPress**; lần đầu gọi có thể báo "Could not verify the remote session" (thử lại sau). → Ưu tiên **Claude in Chrome** trên Cốc Cốc của người dùng (đã đăng nhập sẵn).
14. **Computer use không được thao tác website trong trình duyệt cài trên máy** (Cốc Cốc, Chrome…) – chỉ xem. Muốn thao tác web phải dùng Claude in Chrome hoặc trình duyệt tích hợp, kể cả khi người dùng "cho phép".
15. **GitHub Desktop qua computer use không dùng được** (02/12/2026): cửa sổ Electron chụp ra trắng/cũ, nhấp và gõ không có tác dụng; còn phải cấp quyền cho cả `githubdesktop.exe` trong thư mục `app-3.7.1`. → Push bằng đường cloud (tệp 02 mục D).
16. Một số trang trả về JS bị chặn đọc (`[BLOCKED: Cookie/query string data]`) khi kết quả chứa URL có query → đừng trả về `location.href` hay chuỗi có `?…`; trả về số liệu đã tóm tắt.

## Git trên máy người dùng (thư mục kết nối qua `device_bash`)

17. Ổ Windows gắn vào máy ảo làm mọi tệp có quyền thực thi → `git status` báo sửa tất cả. → `git config core.fileMode false` (đã đặt trong repo này).
18. Mặc định **không xoá được tệp** trong thư mục kết nối (`rm` báo Operation not permitted) – cả git cũng hỏng vì không xoá được `.lock`. → Gọi `device_request_delete_permission` một lần cho thư mục repo trước khi commit/xoá.
19. Máy ảo trên máy người dùng và máy cloud **đều không vào được `yomihub-project.github.io`** bằng curl (proxy 403). Máy cloud **clone/push GitHub được** qua git proxy (`add_repo`). Kiểm tra website thì dùng trình duyệt.
20. Ghi đè hàng loạt tệp vào thư mục máy người dùng: tar ở cloud → `device_commit_files` → `tar --overwrite -xf` (không giải nén kiểu thường vì tar sẽ xoá rồi tạo lại tệp).
21. GitHub báo repo đã đổi địa chỉ → remote chuẩn: `https://github.com/YomiHub-Project/Yomi-Website.git`.

## Nội dung

22. Số liệu dễ lệch giữa các nơi (README ghi Game Mod 0.0.5.1 / 12 game trong khi website đã 0.0.9 / 14 game; trang Liên kết ghi "3 dự án" khi đã có 4). → Khi đổi một con số, `grep` toàn repo tìm mọi nơi nhắc tới.
23. Khi làm lại giao diện, kiểm chứng **không mất chữ nào**: so tập từ (Counter) của nội dung cũ (bỏ header/footer) với nội dung mới – chỉ được phép mất chữ của menu cũ.

24. **Sửa phần About / cài đặt repo bằng `gh api` từ máy cloud bị proxy chặn** ("Repository settings writes are not permitted") – đọc thì được. → Sửa qua Claude in Chrome: trang repo → bánh răng cạnh *About* → Description / Website (bỏ tick *Use your GitHub Pages website* nếu muốn trỏ trang con) / Topics (gõ cách nhau bằng dấu cách) → *Save changes*; kiểm tra lại bằng `gh api repos/YomiHub-Project/Yomi-Website`. (02/12/2026)

25. **Máy Windows của chủ dự án không có Python** (09/12/2026; chỉ có lối tắt Microsoft Store, WSL chưa cài bản phân phối) nên không chạy được `build_site.py` / `wp_export.py`. → Khi chỉ sửa nội dung giữa header và footer: sửa bằng PowerShell (đọc/ghi UTF-8 **không BOM**, giữ xuống dòng LF), kiểm vùng `yomi:*` không đổi bằng `git diff`, kiểm liên kết/#anchor bằng script PowerShell. Script `.ps1` có chữ Việt phải lưu UTF-8 **có BOM** (PowerShell 5.1 đọc ANSI), và dấu ’ (U+2019) trong chuỗi nháy đơn bị PowerShell coi là dấu nháy → dùng `&rsquo;`. Bản WordPress cần chạy `wp_export.py` ở máy có Python.
26. **Trang Tải về YomiHub: dung lượng và SHA-256 lấy từ `SHA256SUMS-<ver>.txt` + kích thước tệp trong `output\<ver>` của repo YomiHub-Project**, rồi đối chiếu với `digest` của từng asset trong GitHub Release API (`/releases/tags/v<ver>`) trước khi ghi lên trang. (09/12/2026)
27. **Thêm một sản phẩm mới vào website** (Yomi-VPN, 09/12/2026) → thêm `dict(...)` vào `PRODUCTS` và id vào `SWITCHER` trong `tools/build_site.py`; trong `assets/yomi.css` thêm khối màu `.p-<id>` + 2 dòng chế độ tối, và mở rộng mọi quy tắc đang khoanh phạm vi `.p-office …` (toc, section, stats, card, tag, dl, size) sang `.p-<id>`; thêm thẻ ở `projects/index.html`, `links/index.html` và README. Chạy `build_site.py` cập nhật khung cả 35 trang (eco-bar + chân trang có cột mới).
28. **Sản phẩm chưa có trong `WP` của `wp_export.py` thì menu/chân trang bản WordPress của các sản phẩm khác sẽ trỏ sang GitHub Pages** (trái quy tắc "WordPress ↔ WordPress"). Lệnh vẫn chạy, không báo lỗi. → Trước lần xuất WordPress kế tiếp: hoặc tạo 8 trang WordPress cho Yomi-VPN và thêm id vào `WP`, hoặc lọc `vpn` khỏi menu khi xuất. (09/12/2026)
29. **Bản clone trên máy chủ dự án có thể cũ hơn GitHub** (bản 0.6.9 và Yomi-VPN được commit từ phiên khác). Lần 0.7.0 tôi sửa trên bản 0.6.7 nên push bị từ chối. → Luôn `git fetch` + `git status -sb` trước khi sửa; nếu bị sau `origin/main` thì `git merge --ff-only` trước. (11/12/2026)
30. **Đổi tên tệp phát hành làm liên kết tải cũ hỏng** (01/01/2027) → đăng tệp tên mới lên Release trước, kiểm `digest`, sửa và đẩy trang web, sau đó thử mọi liên kết tải trả về 200.
