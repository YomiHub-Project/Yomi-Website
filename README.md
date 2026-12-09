# Yomi-Website

Website chính thức của **Yomi-Project**, hệ sinh thái ứng dụng mã nguồn mở, miễn phí và tôn trọng quyền riêng tư cho Android, Windows và Linux. Một website tĩnh gom trang giới thiệu, tải về, hướng dẫn và chính sách quyền riêng tư của cả 4 ứng dụng, dùng chung một giao diện và một hệ thống menu.

🌐 **https://yomihub-project.github.io/Yomi-Website/**

| Dự án | Mô tả | Website | Mã nguồn & bản cài |
|---|---|---|---|
| <img src="assets/icon-512.png" width="20"> **YomiHub** | Đọc truyện tranh, tiểu thuyết, xem phim & anime, Tủ Sách Cá Nhân · Android, Android TV, Windows, Samsung TV | [Trang chủ](https://yomihub-project.github.io/Yomi-Website/) · [English](https://yomihub-project.github.io/Yomi-Website/en/) | [YomiHub-Project](https://github.com/YomiHub-Project/YomiHub-Project) |
| <img src="applied-astrology/assets/logo-68.png" width="20"> **Yomi-Tử Vi Ứng Dụng** (Yomi-Applied Astrology) | Lá số Tử Vi theo phương pháp Bửu Đình, Âm lịch 1900–2099, chạy ngoại tuyến · Android, Windows | [applied-astrology/](https://yomihub-project.github.io/Yomi-Website/applied-astrology/) | [Applied-Astrology-T-Vi-](https://github.com/YomiHub-Project/Applied-Astrology-T-Vi-) |
| <img src="yomi-office/assets/logo.png" width="20"> **Yomi-Office Open Source** | Bộ văn phòng ngoại tuyến: Word, Excel, PowerPoint, PDF, OCR, MathType, Trợ lý A.I · Android, Windows | [yomi-office/](https://yomihub-project.github.io/Yomi-Website/yomi-office/) · [English](https://yomihub-project.github.io/Yomi-Website/yomi-office/en/) | [Yomi-Office-Open-Source](https://github.com/YomiHub-Project/Yomi-Office-Open-Source) |
| <img src="yomi-vpn/assets/logo.png" width="20"> **Yomi-VPN** | VPN, Tor, Cloudflare WARP, OpenVPN, WireGuard, SoftEther/VPN Gate, Xray, DNS-over-HTTPS · Android, Windows | [yomi-vpn/](https://yomihub-project.github.io/Yomi-Website/yomi-vpn/) · [English](https://yomihub-project.github.io/Yomi-Website/yomi-vpn/en/) | [Yomi-VPN](https://github.com/YomiHub-Project/Yomi-VPN) |
| <img src="game-mod/assets/logo.png" width="20"> **Yomi-Game Mod Launcher** | Trình khởi chạy & quản lý mod hình ảnh/skin cho 14 game · Windows, Android, Linux (Wine/Proton) | [game-mod/](https://yomihub-project.github.io/Yomi-Website/game-mod/) | [Yomi-Game-Mode](https://github.com/YomiHub-Project/Yomi-Game-Mode) |
| <img src="assets/yomi-project-logo.png" width="20"> **Yomi-Project** | Giới thiệu hệ sinh thái và danh bạ liên kết chính thức | [Giới thiệu](https://yomihub-project.github.io/Yomi-Website/projects/) · [Liên kết](https://yomihub-project.github.io/Yomi-Website/links/) | [Tổ chức GitHub](https://github.com/YomiHub-Project) |

> 🤖 **Dành cho AI / người đóng góp:** đọc thư mục [`A.I Brain - Second Brain/`](A.I%20Brain%20-%20Second%20Brain/00_README_READ_FIRST_DOC_TRUOC.md) (kiến trúc, quy trình, bài học kinh nghiệm, nhật ký) trước khi sửa repo – quy định trong `CLAUDE.md` / `AGENTS.md`.

## Giao diện và điều hướng

Mọi trang (27 tệp HTML) dùng chung một bộ khung:

- **Thanh hệ sinh thái** (trên cùng): chuyển giữa YomiHub, Tử Vi, Office, Game Mod, trang Giới thiệu và Liên kết; nút **VI / EN** và nút **sáng / tối**. Trên điện thoại, danh sách dự án gom vào nút **☰ Menu**.
- **Thanh trang của dự án**: logo, tên dự án và các trang *Trang chủ · Tải về · Hướng dẫn · Quyền riêng tư* (Game Mod thêm *Tác giả*), kèm nút GitHub và nút Tải về.
- **Chân trang**: liên kết tới mọi trang của cả 5 mục, GitHub và trang báo lỗi của từng dự án, cùng ghi chú pháp lý của dự án đang xem.
- **Ngôn ngữ**: YomiHub, Yomi-Office và Yomi-VPN có tệp tiếng Anh riêng (`en/`); Tử Vi, Game Mod, Giới thiệu và Liên kết song ngữ ngay trong trang. Nút VI/EN hoạt động giống nhau ở mọi trang, lựa chọn được ghi nhớ (`localStorage['yomi-lang']`) khi chuyển sang dự án khác. Trang song ngữ vẫn nhận `?lang=en` / `?lang=vi`.
- **Màu sắc**: giao diện chung, mỗi dự án có một màu nhấn riêng (YomiHub tím, Tử Vi vàng kim, Office xanh dương, Game Mod tím violet, Yomi-Project xanh lam). Có chế độ tối, mặc định theo hệ điều hành.
- Website vẫn đọc và chuyển trang được khi tắt JavaScript. Phông Be Vietnam Pro tự lưu trữ (`assets/fonts`, giấy phép OFL). Tài nguyên ngoài duy nhất là GitHub Releases API, dùng để lấy phiên bản mới nhất.

## Cấu trúc thư mục

```
index.html, download.html, guide.html, privacy.html   YomiHub (tiếng Việt)
en/                                                   YomiHub (English)
applied-astrology/                                    Yomi-Tử Vi Ứng Dụng (song ngữ)
yomi-office/, yomi-office/en/                         Yomi-Office Open Source (Việt / English)
yomi-vpn/, yomi-vpn/en/                               Yomi-VPN (Việt / English)
game-mod/                                             Yomi-Game Mod Launcher (song ngữ)
  ├─ extensions.json, icons/                          Kho Extension chính thức
  └─ hashdb/, hashfix/                                Dữ liệu hash cho công cụ sửa mod
genshin-tools/                                        Dữ liệu Genshin (tokafew420, MIT)
projects/, links/                                     Giới thiệu Yomi-Project & danh bạ liên kết (song ngữ)
assets/yomi.css, assets/yomi.js                       Giao diện + khung dùng chung cho mọi trang
assets/site.js                                        Tính năng riêng của YomiHub (tìm trong hướng dẫn, SHA-256, gợi ý ngôn ngữ)
game-mod/assets/gm.js                                 Tải bản mới nhất từ GitHub Releases, hiển thị Kho Extension
yomi-office/assets/office.js                          Hiển thị số phiên bản mới nhất
tools/build_site.py                                   Sinh header / menu / footer cho mọi trang
tools/wp_export.py, wp-export/                        Xuất trang sang WordPress.com (xem mục Bản WordPress)
A.I Brain - Second Brain/, CLAUDE.md, AGENTS.md       Bộ nhớ dự án cho AI: kiến trúc, quy trình, bài học, nhật ký
```

## Sửa website

**Nội dung** của mỗi trang nằm trực tiếp trong tệp HTML, giữa header và footer. Sửa tại đó như bình thường.

**Header, menu, footer, icon, liên kết CSS/JS** được sinh tự động. Trong mỗi trang, các vùng này nằm giữa những chú thích `<!-- yomi:head:… -->`, `<!-- yomi:header:… -->`, `<!-- yomi:footer:… -->`; **không sửa tay** các vùng đó. Muốn đổi tên trang, thêm trang hay thêm dự án vào menu, sửa phần cấu hình `PRODUCTS` / `LABELS` ở đầu `tools/build_site.py` rồi chạy:

```bash
python3 tools/build_site.py            # cập nhật khung cho cả 27 trang
python3 tools/build_site.py --check    # chỉ kiểm tra (trả mã lỗi nếu có trang chưa cập nhật)
```

Thêm một trang mới: chép một trang cùng dự án, giữ 3 cặp chú thích `yomi:*`, thay nội dung, thêm khoá trang vào `pages` của dự án (và vào `LABELS` nếu là loại trang mới), rồi chạy lệnh trên.

**Giao diện** nằm trong `assets/yomi.css`, gồm biến màu sáng/tối (mục 2), màu nhấn từng dự án (mục 3), khung trang (mục 5–7), thành phần dùng chung (mục 8) và phần riêng của từng dự án (mục 9–12).

## Khi phát hành bản mới

| Dự án | Cần cập nhật |
|---|---|
| YomiHub | Số phiên bản, tên tệp, SHA-256 trong `download.html` và `en/download.html`; mục "Có gì mới" ở `index.html` và `en/index.html`. |
| Tử Vi | Phiên bản, tên tệp, dung lượng trong `applied-astrology/download.html` (12 liên kết `releases/download/v<ver>/…`) và nút tải ở `applied-astrology/index.html`. |
| Office | Phiên bản, tên tệp, dung lượng trong `yomi-office/download.html` và `yomi-office/en/download.html`; huy hiệu phiên bản ở trang chủ hai thứ tiếng. |
| VPN | Phiên bản, tên tệp, dung lượng, SHA-256 trong `yomi-vpn/download.html` và `yomi-vpn/en/download.html` (trang sinh từ một bộ nguồn nên sửa cả hai bản); huy hiệu ở trang chủ hai thứ tiếng. Chưa có trang WordPress. |
| Game Mod | Phiên bản dự phòng và tên tệp trong `game-mod/download.html` và `game-mod/assets/gm.js`; dòng phiên bản ở `game-mod/index.html` và `guide.html`. |
| Tất cả | Huy hiệu phiên bản trên `projects/index.html` và `links/index.html`. |

## Kho Extension của Yomi-Game Mod Launcher (`game-mod/extensions.json`)

Từ bản 0.0.5, launcher **không nhúng sẵn extension**. Người dùng mở *Kho Extension* rồi cài từ tệp này (nguồn dự phòng: `raw.githubusercontent.com/YomiHub-Project/Yomi-Website/main/game-mod/extensions.json`). Logo mỗi extension là `game-mod/icons/<id>.png` (PNG 128 px, ≤ 512 KB). Trang [Hướng dẫn → Kho Extension](https://yomihub-project.github.io/Yomi-Website/game-mod/guide.html#kho-extension) đọc trực tiếp tệp này.

| Logo | ID | Game | Phiên bản | Kiểu mod | Repo extension |
|---|---|---|---|---|---|
| <img src="game-mod/icons/gi.png" width="24"> | `gi` | Genshin Impact | 1.0.2 | 3Dmigoto | [Genshin-Impact-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Genshin-Impact-Mod-Tool-Yomi) |
| <img src="game-mod/icons/hi3.png" width="24"> | `hi3` | Honkai Impact 3rd | 1.0.2 | 3Dmigoto | [Honkai-Impact-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Honkai-Impact-Mod-Tool-Yomi) |
| <img src="game-mod/icons/hsr.png" width="24"> | `hsr` | Honkai: Star Rail | 1.0.2 | 3Dmigoto | [Honkai-Star-Rail-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Honkai-Star-Rail-Mod-Tool-Yomi) |
| <img src="game-mod/icons/wuwa.png" width="24"> | `wuwa` | Wuthering Waves | 1.0.3 | 3Dmigoto | [Wuthering-Waves-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Wuthering-Waves-Mod-Tool-Yomi) |
| <img src="game-mod/icons/zzz.png" width="24"> | `zzz` | Zenless Zone Zero | 1.0.3 | 3Dmigoto | [Zenless-Zone-Zero-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Zenless-Zone-Zero-Mod-Tool-Yomi) |
| <img src="game-mod/icons/ef.png" width="24"> | `ef` | Arknights: Endfield | 1.0.2 | 3Dmigoto | [Arknight-Endfield-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Arknight-Endfield-Mod-Tool-Yomi) |
| <img src="game-mod/icons/tof.png" width="24"> | `tof` | Tower of Fantasy | 1.0.2 | 3Dmigoto | [Tower-Of-Fantasy-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Tower-Of-Fantasy-Mod-Tool-Yomi) |
| <img src="game-mod/icons/ba.png" width="24"> | `ba` | Blue Archive | 1.0.2 | thay tệp asset | [Blue-Archive-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Blue-Archive-Mod-Tool-Yomi) |
| <img src="game-mod/icons/pgr.png" width="24"> | `pgr` | Punishing: Gray Raven | 1.0.2 | thay tệp asset | [Punishing-Gray-Raven-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Punishing-Gray-Raven-Mod-Tool-Yomi) |
| <img src="game-mod/icons/ag.png" width="24"> | `ag` | Aether Gazer | 1.0.2 | thay tệp asset | [Aether-Gazer-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Aether-Gazer-Mod-Tool-Yomi) |
| <img src="game-mod/icons/sds.png" width="24"> | `sds` | The Seven Deadly Sins | 1.0.2 | thay tệp asset | [The-Seven-Deadly-Sins-Mod-Tool-Yomi](https://github.com/YomiHub-Project/The-Seven-Deadly-Sins-Mod-Tool-Yomi) |
| <img src="game-mod/icons/gta5.png" width="24"> | `gta5` | Grand Theft Auto V | 1.0.0 | thay tệp asset | [Grand-Theft-Auto-V-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Grand-Theft-Auto-V-Mod-Tool-Yomi) |
| <img src="game-mod/icons/w3.png" width="24"> | `w3` | The Witcher 3: Wild Hunt | 1.0.0 | thay tệp asset | [The-Witcher-3-Mod-Tool-Yomi](https://github.com/YomiHub-Project/The-Witcher-3-Mod-Tool-Yomi) |
| <img src="game-mod/icons/lol.png" width="24"> | `lol` | League of Legends | 1.0.0 | thay tệp asset | [League-Of-Legend-Mod-Tool-Yomi](https://github.com/YomiHub-Project/League-Of-Legend-Mod-Tool-Yomi) |

- Cấu trúc tệp: `schema` (= 1), `name` {vi, en}, `updated`, `app`, `guide`, `extensions[]`. Mỗi mục gồm `id`, `repo`, `version`, `name` / `description` {vi, en}, `icon`, `manifest` (URL `extension.json` trong repo), `modType` (`migoto` / `asset`), `nsfw` và tuỳ chọn `contentNote` {vi, en}.
- **Phát hành bản mới của một extension**: tăng `version` trong `extension.json` của repo `*-Mod-Tool-Yomi`, tăng đúng `version` đó trong `game-mod/extensions.json` và đổi `updated`.
- **Thêm game mới**: tạo repo `<Tên-Game>-Mod-Tool-Yomi` có `extension.json` (xem [EXTENSION_GUIDE](https://github.com/YomiHub-Project/Yomi-Game-Mode/blob/main/docs/EXTENSION_GUIDE.md)), thêm logo vào `game-mod/icons/` và một mục vào `extensions[]`.
- Tên và logo game thuộc về nhà phát hành tương ứng; launcher chỉ phục vụ mod hình ảnh/skin, không hỗ trợ cheat.

## Bản WordPress

Một số trang có bản sao trên https://yomihubproject.wordpress.com (mẫu *Blank*, style nội tuyến, không JavaScript). Danh sách đầy đủ ở trang [Liên kết](https://yomihub-project.github.io/Yomi-Website/links/).

| Phần | Tiếng Việt | English | ID trang WordPress |
|---|---|---|---|
| YomiHub | [/](https://yomihubproject.wordpress.com/) | [/en/](https://yomihubproject.wordpress.com/en/) | 4–11 |
| Tử Vi | [/tu-vi-ung-dung/](https://yomihubproject.wordpress.com/tu-vi-ung-dung/) | [/applied-astrology/](https://yomihubproject.wordpress.com/applied-astrology/) | 53, 55–61 |
| Office | [/yomi-office/](https://yomihubproject.wordpress.com/yomi-office/) | [/yomi-office-en/](https://yomihubproject.wordpress.com/yomi-office-en/) | 9101–9104, 9111–9114 |
| Game Mod | [/game-mod/](https://yomihubproject.wordpress.com/game-mod/) | [/game-mod-en/](https://yomihubproject.wordpress.com/game-mod-en/) | 9172–9176, 9177–9181 |
| Yomi-Project | [/yomi-project/](https://yomihubproject.wordpress.com/yomi-project/) | [/yomi-project-en/](https://yomihubproject.wordpress.com/yomi-project-en/) | 9123–9126 |

Nội dung WordPress sinh tự động từ các trang GitHub Pages bằng **một lệnh duy nhất** (cần `beautifulsoup4` và `soupsieve`):

```bash
python3 tools/wp_export.py              # xuất cả 38 trang vào wp-export/
python3 tools/wp_export.py aa office    # chỉ một số phần: hub, aa, office, gm, yp
```

- Script đọc `assets/yomi.css`, tính sẵn màu (chế độ sáng) rồi ghi vào `style="…"` của từng phần tử, vì WordPress.com không chạy JavaScript và không nạp CSS riêng. Giao diện bản WordPress vì vậy giống hệt GitHub Pages, có đủ thanh menu và chân trang.
- Trang song ngữ được tách thành bản Việt và bản Anh. Nút VI/EN và các liên kết nội bộ trỏ sang đường dẫn WordPress (bảng `WP` ở đầu script). Trang không có trong bảng thì trỏ về GitHub Pages.
- Bản WordPress của Tử Vi và Office không chứa liên kết tới YomiHub (danh sách `NO_HUB`).
- Tệp xuất: `wp-export/*.html` (YomiHub), `wp-export/applied-astrology/{vi,en}_*.html`, `wp-export/yomi-office/{vi,en}_*.html`, `wp-export/game-mod/{vi,en}_*.html`, `wp-export/yomi-project/{projects,links}-{vi,en}.html`. Mỗi tệp là một khối `<!-- wp:html -->`; dán vào trang WordPress tương ứng (mẫu *Blank*).
- Sửa trang GitHub ⇒ chạy lại lệnh trên rồi **cập nhật nội dung theo ID trang** (không nhập lại hay tạo trang mới, để tránh trùng). `wp-export/yomi-office/yomi-office-wordpress-import.xml` chỉ dùng cho lần nhập đầu tiên.

## Lịch sử địa chỉ

- 26/11/2026: website YomiHub chuyển từ `docs/` của repo YomiHub-Project; địa chỉ cũ `yomihub-project.github.io/YomiHub-Project/` tự chuyển hướng về đây.
- 27/11/2026: website Tử Vi chuyển từ `docs/` của repo Applied-Astrology-T-Vi-; địa chỉ cũ tự chuyển hướng về đây.
- 12/2026: hợp nhất giao diện và menu của cả 27 trang (`assets/yomi.css`, `assets/yomi.js`, `tools/build_site.py`); 4 script xuất WordPress gộp thành `tools/wp_export.py`.

## Giấy phép

Mã nguồn website phát hành theo [GNU GPL v3.0](LICENSE). Phông Be Vietnam Pro theo giấy phép SIL OFL 1.1. Dữ liệu trong `genshin-tools/` theo giấy phép MIT của tokafew420 (`genshin-tools/LICENSE-tokafew420.txt`). Microsoft Office, Word, Excel, PowerPoint là nhãn hiệu của Microsoft; tên và logo game thuộc về nhà phát hành tương ứng.
