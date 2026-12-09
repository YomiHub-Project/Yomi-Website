# 10 · Cấu trúc thư mục

```
Yomi-Website/
├─ CLAUDE.md, AGENTS.md            Bắt buộc AI đọc "A.I Brain - Second Brain/" trước khi làm
├─ A.I Brain - Second Brain/       Bộ nhớ dự án (tệp 00–12)
├─ README.md, LICENSE (GPL-3.0), .nojekyll
├─ index.html, download.html, guide.html, privacy.html     YomiHub (vi)
├─ en/                                                     YomiHub (en)
├─ applied-astrology/              Tử Vi (song ngữ) + assets/logo-68.png
├─ yomi-office/, yomi-office/en/   Office (vi / en) + assets/ (logo, favicon, office.js)
├─ yomi-vpn/, yomi-vpn/en/         Yomi-VPN (vi / en) + assets/ (logo.png, favicon.png)
├─ game-mod/                       Game Mod (song ngữ)
│   ├─ assets/ (logo.png, gm.js)
│   ├─ extensions.json, icons/<id>.png    Kho Extension (launcher đọc trực tiếp – không đổi đường dẫn)
│   └─ hashdb/, hashfix/                  Dữ liệu cho công cụ sửa mod (không phải trang web)
├─ genshin-tools/                  Dữ liệu Genshin (tokafew420, MIT) – không phải trang web
├─ projects/index.html             Giới thiệu Yomi-Project (About)
├─ links/index.html                Danh bạ liên kết chính thức
├─ assets/
│   ├─ yomi.css, yomi.js           Giao diện + khung chung
│   ├─ site.js                     Tính năng riêng YomiHub
│   ├─ fonts/                      Be Vietnam Pro (OFL)
│   └─ icon-*.png, favicon*, yomi-project-logo*.png, banner…
├─ tools/
│   ├─ build_site.py               Sinh khung trang
│   └─ wp_export.py                Xuất WordPress
└─ wp-export/                      Bản WordPress (sinh tự động, đừng sửa tay)
    ├─ *.html, en_*.html           YomiHub
    ├─ applied-astrology/{vi,en}_*.html
    ├─ yomi-office/{vi,en}_*.html  (+ yomi-office-wordpress-import.xml – chỉ dùng lần nhập đầu)
    ├─ game-mod/{vi,en}_*.html
    └─ yomi-project/{projects,links}-{vi,en}.html
```

Đường dẫn công khai phải giữ ổn định (ứng dụng và trang khác trỏ vào): `game-mod/extensions.json`, `game-mod/icons/`, `game-mod/guide.html#kho-extension`, các trang `download.html`.
