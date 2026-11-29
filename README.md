# Yomi-Website

Website chính thức của **YomiHub** – ứng dụng đọc truyện tranh, tiểu thuyết và xem phim/anime (Android, Android TV, Windows).

🌐 **https://yomihub-project.github.io/Yomi-Website/**

| Trang | GitHub – Tiếng Việt | GitHub – English | WordPress – Tiếng Việt | WordPress – English |
|---|---|---|---|---|
| Trang Chủ | [index.html](https://yomihub-project.github.io/Yomi-Website/index.html) | [en/index.html](https://yomihub-project.github.io/Yomi-Website/en/index.html) | [https://yomihubproject.wordpress.com/](https://yomihubproject.wordpress.com/) | [https://yomihubproject.wordpress.com/en/](https://yomihubproject.wordpress.com/en/) |
| Tải Về | [download.html](https://yomihub-project.github.io/Yomi-Website/download.html) | [en/download.html](https://yomihub-project.github.io/Yomi-Website/en/download.html) | [https://yomihubproject.wordpress.com/tai-ve/](https://yomihubproject.wordpress.com/tai-ve/) | [https://yomihubproject.wordpress.com/en-download/](https://yomihubproject.wordpress.com/en-download/) |
| Hướng Dẫn | [guide.html](https://yomihub-project.github.io/Yomi-Website/guide.html) | [en/guide.html](https://yomihub-project.github.io/Yomi-Website/en/guide.html) | [https://yomihubproject.wordpress.com/huong-dan/](https://yomihubproject.wordpress.com/huong-dan/) | [https://yomihubproject.wordpress.com/en-guide/](https://yomihubproject.wordpress.com/en-guide/) |
| Chính Sách Quyền Riêng Tư | [privacy.html](https://yomihub-project.github.io/Yomi-Website/privacy.html) | [en/privacy.html](https://yomihub-project.github.io/Yomi-Website/en/privacy.html) | [https://yomihubproject.wordpress.com/chinh-sach-quyen-rieng-tu/](https://yomihubproject.wordpress.com/chinh-sach-quyen-rieng-tu/) | [https://yomihubproject.wordpress.com/en-privacy/](https://yomihubproject.wordpress.com/en-privacy/) |

- Mã nguồn ứng dụng & bản cài: https://github.com/YomiHub-Project/YomiHub-Project (mục **Releases**).
- Trang Tải Về tự lấy liên kết bản mới nhất từ GitHub Releases.
- Website tĩnh (HTML/CSS/JS), phông Be Vietnam Pro tự lưu trữ (`assets/fonts`, giấy phép OFL), không tải tài nguyên từ máy chủ ngoài.
- **WordPress** (site https://yomihubproject.wordpress.com, mẫu *Blank*): nội dung sinh bằng `python3 tools/wp_inline.py . wp-export`.
- Chuyển từ thư mục `docs/` của repo YomiHub-Project ngày 26/11/2026; địa chỉ cũ `yomihub-project.github.io/YomiHub-Project/` tự chuyển hướng về đây.

## Yomi-Tử Vi Ứng Dụng (Yomi-Applied Astrology)

Website của app Tử Vi nằm trong thư mục [`applied-astrology/`](applied-astrology/) (song ngữ Việt/Anh trong cùng trang, nút đổi ngôn ngữ).

🌐 **https://yomihub-project.github.io/Yomi-Website/applied-astrology/**

| Trang | GitHub (Việt/Anh, nút đổi ngôn ngữ) | WordPress – Tiếng Việt | WordPress – English |
|---|---|---|---|
| Trang Chủ | [applied-astrology/index.html](https://yomihub-project.github.io/Yomi-Website/applied-astrology/index.html) | [https://yomihubproject.wordpress.com/tu-vi-ung-dung/](https://yomihubproject.wordpress.com/tu-vi-ung-dung/) | [https://yomihubproject.wordpress.com/applied-astrology/](https://yomihubproject.wordpress.com/applied-astrology/) |
| Tải Xuống | [applied-astrology/download.html](https://yomihub-project.github.io/Yomi-Website/applied-astrology/download.html) | [https://yomihubproject.wordpress.com/tu-vi-ung-dung/tai-xuong/](https://yomihubproject.wordpress.com/tu-vi-ung-dung/tai-xuong/) | [https://yomihubproject.wordpress.com/applied-astrology/download/](https://yomihubproject.wordpress.com/applied-astrology/download/) |
| Hướng Dẫn Sử Dụng | [applied-astrology/guide.html](https://yomihub-project.github.io/Yomi-Website/applied-astrology/guide.html) | [https://yomihubproject.wordpress.com/tu-vi-ung-dung/huong-dan/](https://yomihubproject.wordpress.com/tu-vi-ung-dung/huong-dan/) | [https://yomihubproject.wordpress.com/applied-astrology/guide/](https://yomihubproject.wordpress.com/applied-astrology/guide/) |
| Chính Sách Quyền Riêng Tư | [applied-astrology/privacy.html](https://yomihub-project.github.io/Yomi-Website/applied-astrology/privacy.html) | [https://yomihubproject.wordpress.com/tu-vi-ung-dung/chinh-sach-quyen-rieng-tu/](https://yomihubproject.wordpress.com/tu-vi-ung-dung/chinh-sach-quyen-rieng-tu/) | [https://yomihubproject.wordpress.com/applied-astrology/privacy/](https://yomihubproject.wordpress.com/applied-astrology/privacy/) |

- Mã nguồn & bản cài: https://github.com/YomiHub-Project/Applied-Astrology-T-Vi- (mục **Releases**).
- Mỗi bản phát hành: cập nhật phiên bản, tên tệp, dung lượng, bản cũ trong `applied-astrology/download.html` (12 link `releases/download/v<ver>/…`).
- CSS/JS dùng chung: `applied-astrology/assets/aa.css`, `aa.js`; không tải tài nguyên từ máy chủ ngoài.
- **WordPress** (mẫu *Blank*, link ở bảng trên): nội dung sinh bằng `python3 tools/wp_inline_aa.py . wp-export/applied-astrology` (style nội tuyến, tách Việt/Anh – nút English/Tiếng Việt chuyển giữa 2 bản, không liên kết về YomiHub; chữ gradient đổi sang màu đặc vì WordPress.com lọc `background-clip`). Sửa trang GitHub ⇒ chạy lại lệnh này rồi cập nhật 8 trang WordPress.
- Chuyển từ thư mục `docs/` của repo Applied-Astrology-T-Vi- ngày 27/11/2026; địa chỉ cũ `yomihub-project.github.io/Applied-Astrology-T-Vi-/` tự chuyển hướng về đây.

## Yomi-Office Open Source

Website của bộ ứng dụng văn phòng Yomi-Office Open Source nằm trong thư mục [`yomi-office/`](yomi-office/) — bản tiếng Việt ở `yomi-office/*.html`, bản tiếng Anh ở `yomi-office/en/*.html`; nút **English / Tiếng Việt** chuyển sang cùng trang ở ngôn ngữ kia.

🌐 **https://yomihub-project.github.io/Yomi-Website/yomi-office/**

| Trang | GitHub – Tiếng Việt | GitHub – English | WordPress – Tiếng Việt | WordPress – English |
|---|---|---|---|---|
| Trang Chủ | [index.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/index.html) | [en/index.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/en/index.html) | [https://yomihubproject.wordpress.com/yomi-office/](https://yomihubproject.wordpress.com/yomi-office/) | [https://yomihubproject.wordpress.com/yomi-office-en/](https://yomihubproject.wordpress.com/yomi-office-en/) |
| Tải Xuống | [download.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/download.html) | [en/download.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/en/download.html) | [https://yomihubproject.wordpress.com/yomi-office/tai-xuong/](https://yomihubproject.wordpress.com/yomi-office/tai-xuong/) | [https://yomihubproject.wordpress.com/yomi-office-en/download/](https://yomihubproject.wordpress.com/yomi-office-en/download/) |
| Hướng Dẫn Sử Dụng | [guide.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/guide.html) | [en/guide.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/en/guide.html) | [https://yomihubproject.wordpress.com/yomi-office/huong-dan/](https://yomihubproject.wordpress.com/yomi-office/huong-dan/) | [https://yomihubproject.wordpress.com/yomi-office-en/guide/](https://yomihubproject.wordpress.com/yomi-office-en/guide/) |
| Chính Sách Quyền Riêng Tư | [privacy.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/privacy.html) | [en/privacy.html](https://yomihub-project.github.io/Yomi-Website/yomi-office/en/privacy.html) | [https://yomihubproject.wordpress.com/yomi-office/chinh-sach-quyen-rieng-tu/](https://yomihubproject.wordpress.com/yomi-office/chinh-sach-quyen-rieng-tu/) | [https://yomihubproject.wordpress.com/yomi-office-en/privacy/](https://yomihubproject.wordpress.com/yomi-office-en/privacy/) |

- Mã nguồn & bản cài: https://github.com/YomiHub-Project/Yomi-Office-Open-Source (mục **Releases**).
- Mỗi bản phát hành: cập nhật phiên bản, tên tệp, dung lượng trong `yomi-office/download.html` và `yomi-office/en/download.html` (link `releases/download/v<ver>/…`).
- CSS/JS dùng chung: `yomi-office/assets/office.css`, `office.js`; không tải tài nguyên từ máy chủ ngoài.
- **WordPress** (mẫu *Blank*): nội dung sinh bằng `python3 tools/wp_inline_office.py` (style nội tuyến, không JS, nút English/Tiếng Việt chuyển giữa 2 bản, không liên kết về YomiHub) → `wp-export/yomi-office/`. Sửa trang GitHub ⇒ chạy lại lệnh này rồi cập nhật 8 trang WordPress.
- 8 trang WordPress được tạo bằng cách **nhập tệp WXR** `wp-export/yomi-office/yomi-office-wordpress-import.xml` (trang cha `yomi-office` / `yomi-office-en`, mẫu *Blank*, mô tả SEO) qua WordPress.com MCP (`wpcom-content-import-*`) — trình duyệt tự động bị WordPress.com chặn bằng trang chống bot. Lần cập nhật sau: sửa nội dung từng trang (ID 9101–9104, 9111–9114) thay vì nhập lại để tránh tạo trùng.

## Yomi-Game Mod Launcher

Website của trình khởi chạy & quản lý mod native **Yomi-Game Mod Launcher** nằm trong thư mục [`game-mod/`](game-mod/) — song ngữ Việt/Anh ngay trong trang (nút đổi ngôn ngữ, lưu `localStorage`, hỗ trợ `?lang=en` / `?lang=vi`).

🌐 **https://yomihub-project.github.io/Yomi-Website/game-mod/**

| Trang | GitHub Pages (song ngữ VI/EN) | Nội dung |
|---|---|---|
| Trang Chủ | [game-mod/index.html](https://yomihub-project.github.io/Yomi-Website/game-mod/index.html) | Giới thiệu 0.0.5.1: 12 game, Windows 7+ (x86/x64, ARM64 từ Windows 10) & Linux qua Wine/Proton, Skin Menu, FOMOD, 7-Zip đi kèm, 15 nguồn tìm mod |
| Tải Về | [game-mod/download.html](https://yomihub-project.github.io/Yomi-Website/game-mod/download.html) | Lấy link bản mới nhất từ GitHub API `releases/latest` (dự phòng `v0.0.5.1`) + hướng dẫn cài chứng chỉ `Yomi-Project.cer` |
| Hướng Dẫn & Kho Extension | [game-mod/guide.html](https://yomihub-project.github.io/Yomi-Website/game-mod/guide.html) | Hướng dẫn sử dụng + danh sách extension đọc trực tiếp từ `game-mod/extensions.json` (mục `#kho-extension`) |
| Chính Sách Quyền Riêng Tư | [game-mod/privacy.html](https://yomihub-project.github.io/Yomi-Website/game-mod/privacy.html) | Không thu thập dữ liệu; khoá API mod (Nexus…) mã hoá DPAPI trên máy; chỉ kết nối GitHub / trang mod khi người dùng thao tác |

- Mã nguồn & bản cài: https://github.com/YomiHub-Project/Yomi-Game-Mode — bản mới nhất **[v0.0.5.1](https://github.com/YomiHub-Project/Yomi-Game-Mode/releases/tag/v0.0.5.1)** (29/11/2026: + công cụ sửa mod GameBanana — [Yomi-Game-Mod-Fix](https://github.com/YomiHub-Project/Yomi-Game-Mod-Fix), quản lý mod hàng loạt, cập nhật mod GameBanana, skin Simple Trainer GTA V; bản trước [v0.0.5](https://github.com/YomiHub-Project/Yomi-Game-Mode/releases/tag/v0.0.5)), 8 tệp: `Setup.exe`, `.appxbundle`, Portable x64 / x86 / arm64, `x86_64.AppImage`, `Linux-x86_64.tar.gz`, `Yomi-Project.cer`.
- Mỗi bản phát hành: đổi phiên bản dự phòng và tên tệp trong `game-mod/download.html` + `game-mod/assets/gm.js` (thông báo dự phòng) (link `releases/download/v<ver>/YomiGameModLauncher-<ver>-…`) và dòng phiên bản trên `game-mod/index.html`, `guide.html`.
- CSS/JS dùng chung: `game-mod/assets/gm.css`, `gm.js`, logo `game-mod/assets/logo.png`; phông `assets/fonts/` tự lưu trữ. Tài nguyên ngoài chỉ có GitHub Releases API (`download.html`).
- Chưa có bản WordPress cho Game Mod (chỉ GitHub Pages).

### Kho Extension chính thức (`game-mod/extensions.json`)

Từ 0.0.5 ứng dụng **không nhúng sẵn extension**: lần đầu chạy, người dùng mở *Kho Extension* và cài từ kho này (dự phòng: `raw.githubusercontent.com/YomiHub-Project/Yomi-Website/main/game-mod/extensions.json`). Logo của mỗi extension tải từ `game-mod/icons/<id>.png` (PNG 128 px, ≤ 512 KB).

| Logo | ID | Game | Phiên bản | Kiểu mod | Repo extension |
|---|---|---|---|---|---|
| <img src="game-mod/icons/gi.png" width="24"> | `gi` | Genshin Impact | 1.0.2 | 3Dmigoto | [Genshin-Impact-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Genshin-Impact-Mod-Tool-Yomi) |
| <img src="game-mod/icons/hi3.png" width="24"> | `hi3` | Honkai Impact 3rd | 1.0.2 | 3Dmigoto | [Honkai-Impact-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Honkai-Impact-Mod-Tool-Yomi) |
| <img src="game-mod/icons/hsr.png" width="24"> | `hsr` | Honkai: Star Rail | 1.0.2 | 3Dmigoto | [Honkai-Star-Rail-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Honkai-Star-Rail-Mod-Tool-Yomi) |
| <img src="game-mod/icons/wuwa.png" width="24"> | `wuwa` | Wuthering Waves | 1.0.3 | 3Dmigoto | [Wuthering-Waves-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Wuthering-Waves-Mod-Tool-Yomi) |
| <img src="game-mod/icons/zzz.png" width="24"> | `zzz` | Zenless Zone Zero | 1.0.3 | 3Dmigoto | [Zenless-Zone-Zero-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Zenless-Zone-Zero-Mod-Tool-Yomi) |
| <img src="game-mod/icons/ef.png" width="24"> | `ef` | Arknights: Endfield | 1.0.2 | 3Dmigoto | [Arknight-Endfield-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Arknight-Endfield-Mod-Tool-Yomi) |
| <img src="game-mod/icons/tof.png" width="24"> | `tof` | Tower of Fantasy | 1.0.2 | 3Dmigoto | [Tower-Of-Fantasy-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Tower-Of-Fantasy-Mod-Tool-Yomi) |
| <img src="game-mod/icons/ba.png" width="24"> | `ba` | Blue Archive | 1.0.2 | mod asset (thay tệp) | [Blue-Archive-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Blue-Archive-Mod-Tool-Yomi) |
| <img src="game-mod/icons/pgr.png" width="24"> | `pgr` | Punishing: Gray Raven | 1.0.2 | mod asset (thay tệp) | [Punishing-Gray-Raven-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Punishing-Gray-Raven-Mod-Tool-Yomi) |
| <img src="game-mod/icons/ag.png" width="24"> | `ag` | Aether Gazer | 1.0.2 | mod asset (thay tệp) | [Aether-Gazer-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Aether-Gazer-Mod-Tool-Yomi) |
| <img src="game-mod/icons/sds.png" width="24"> | `sds` | The Seven Deadly Sins | 1.0.2 | mod asset (thay tệp) | [The-Seven-Deadly-Sins-Mod-Tool-Yomi](https://github.com/YomiHub-Project/The-Seven-Deadly-Sins-Mod-Tool-Yomi) |
| <img src="game-mod/icons/gta5.png" width="24"> | `gta5` | Grand Theft Auto V | 1.0.0 | mod asset (thay tệp) | [Grand-Theft-Auto-V-Mod-Tool-Yomi](https://github.com/YomiHub-Project/Grand-Theft-Auto-V-Mod-Tool-Yomi) |

- Cấu trúc tệp: `schema` (= 1), `name` {vi, en}, `updated`, `app`, `guide`, `extensions[]` — mỗi mục có `id`, `repo`, `version`, `name` / `description` {vi, en}, `icon` (đường dẫn tương đối), `manifest` (URL `extension.json` trong repo), `modType` (`migoto` = 3Dmigoto / `asset` = thay tệp), `nsfw`, tuỳ chọn `contentNote` {vi, en} (cảnh báo hiển thị trước khi cài, ví dụ GTA V chỉ chơi đơn).
- **Phát hành bản mới của một extension**: sửa `extension.json` trong repo `*-Mod-Tool-Yomi` và tăng `version` → tăng đúng `version` đó trong `game-mod/extensions.json` + đổi `updated` → (nếu đổi logo) thay `game-mod/icons/<id>.png`. Launcher so phiên bản trong kho với bản đã cài để báo "Có bản cập nhật" (hoặc tự cập nhật nếu bật).
- **Thêm game mới**: tạo repo `<Tên-Game>-Mod-Tool-Yomi` có `extension.json` (xem [EXTENSION_GUIDE](https://github.com/YomiHub-Project/Yomi-Game-Mode/blob/main/docs/EXTENSION_GUIDE.md)), thêm logo vào `game-mod/icons/` và một mục vào `extensions[]`. Người dùng cũng có thể thêm kho riêng trong *Cài đặt → Thêm repo extension* (link website hoặc repo GitHub).
- Không đưa logo bên thứ ba vào exe; logo chỉ nằm ở website/kho extension. Tên và logo game thuộc về nhà phát hành tương ứng.

## Hệ sinh thái Yomi-Project (`projects/` & `links/`)

Hai trang tổng quan và danh bạ liên kết chính thức cho hệ sinh thái 4 dự án mã nguồn mở **Yomi-Project** (YomiHub, Yomi-Tử Vi Ứng Dụng / Yomi-Applied Astrology, Yomi-Office Open Source, Yomi-Game Mod Launcher). Song ngữ Việt/Anh ngay trong trang (mặc định Tiếng Việt, lưu lựa chọn vào `localStorage`, hỗ trợ `?lang=en` / `?lang=vi`).

🌐 **https://yomihub-project.github.io/Yomi-Website/projects/** · **https://yomihub-project.github.io/Yomi-Website/links/**

| Trang | GitHub Pages (song ngữ VI/EN) | WordPress – Tiếng Việt | WordPress – English | Tệp xuất WordPress |
|---|---|---|---|---|
| Giới thiệu hệ sinh thái Yomi-Project | [projects/index.html](https://yomihub-project.github.io/Yomi-Website/projects/) | [https://yomihubproject.wordpress.com/yomi-project/](https://yomihubproject.wordpress.com/yomi-project/) | [https://yomihubproject.wordpress.com/yomi-project-en/](https://yomihubproject.wordpress.com/yomi-project-en/) | `wp-export/yomi-project/projects-vi.html`, `projects-en.html` |
| Danh bạ liên kết chính thức | [links/index.html](https://yomihub-project.github.io/Yomi-Website/links/) | [https://yomihubproject.wordpress.com/yomi-project/lien-ket/](https://yomihubproject.wordpress.com/yomi-project/lien-ket/) | [https://yomihubproject.wordpress.com/yomi-project-en/links/](https://yomihubproject.wordpress.com/yomi-project-en/links/) | `wp-export/yomi-project/links-vi.html`, `links-en.html` |

- CSS/JS dùng chung: kế thừa `assets/site.css` (phông Be Vietnam Pro tự lưu trữ) cùng `assets/yomi-project.css` và `assets/yomi-project.js`; không tải tài nguyên từ máy chủ ngoài, không dùng `<svg>` hay `background-clip: text` để đồng nhất giao diện với bản xuất WordPress.
- **WordPress** (mẫu *Blank*, style nội tuyến `<!-- wp:html -->`, tách Việt/Anh): nội dung sinh bằng `python3 tools/wp_inline_yp.py . wp-export/yomi-project` → `wp-export/yomi-project/` (`projects-vi.html`, `projects-en.html`, `links-vi.html`, `links-en.html`). Sửa trang GitHub ⇒ chạy lại lệnh này rồi cập nhật 4 trang WordPress.
- 4 trang WordPress (mẫu *Blank*) được tạo qua WordPress.com MCP; lần cập nhật sau: sửa nội dung từng trang theo ID 9123–9126 (9123: `/yomi-project/`, 9124: `/yomi-project-en/`, 9125: `/yomi-project/lien-ket/`, 9126: `/yomi-project-en/links/`) thay vì tạo mới, để tránh trùng.
