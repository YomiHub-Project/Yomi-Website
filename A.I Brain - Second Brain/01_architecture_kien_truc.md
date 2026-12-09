# 01 · Kiến trúc

## Tổng quan

Website tĩnh thuần HTML/CSS/JS, không framework, không bước build bắt buộc khi xem. 35 trang HTML thuộc 6 "sản phẩm":

| ID | Sản phẩm | Thư mục | Chế độ ngôn ngữ | Trang | Màu nhấn |
|---|---|---|---|---|---|
| `hub` | YomiHub | gốc + `en/` | **pair** (2 tệp vi/en) | index, download, guide, privacy | tím `#6a4ce0` |
| `aa` | Yomi-Tử Vi Ứng Dụng | `applied-astrology/` | **bi** (song ngữ trong 1 tệp) | index, download, guide, privacy | vàng kim `#c98a1b` |
| `office` | Yomi-Office Open Source | `yomi-office/` + `yomi-office/en/` | **pair** | index, download, guide, privacy | xanh `#2563eb` |
| `vpn` | Yomi-VPN | `yomi-vpn/` + `yomi-vpn/en/` | **pair** | index, download, guide, privacy | chàm `#4f46e5` (09/12/2026; chưa có bản WordPress) |
| `gm` | Yomi-Game Mod Launcher | `game-mod/` | **bi** | index, download, guide, privacy, credits | violet `#7c4dff` |
| `yp` | Yomi-Project | `projects/`, `links/` | **bi** | about (=projects), links | xanh lam `#2371e1` |

## Khung trang dùng chung (từ 02/12/2026)

Mỗi trang có 3 vùng **sinh tự động** bởi `tools/build_site.py`:

```
<!-- yomi:head:start -->   charset, viewport, theme-color, <meta name="yomi-mode" content="pair|bi">, icon, yomi.css, yomi.js
<!-- yomi:header:start --> skip-link + header: thanh hệ sinh thái (eco-bar) + thanh trang sản phẩm (product-bar)
<!-- yomi:footer:start --> footer 6 cột + nút lên đầu trang + script riêng của sản phẩm
```

Ngoài 3 vùng đó (thẻ `<html>`, `<title>`, meta SEO, nội dung trong `<div id="content" class="site-content">`) là nội dung viết tay, được giữ nguyên. Thẻ `<body>` cũng do script ghi: `class="p-<product> page-<key>"`.

Cấu hình (tên trang, nhãn vi/en, logo, repo, ghi chú chân trang, thứ tự menu) nằm ở đầu `tools/build_site.py` (`LABELS`, `PRODUCTS`, `SWITCHER`, `YP_PATHS`).

## Ngôn ngữ

- **pair**: nút VI/EN là liên kết sang tệp kia (`a.lang-opt[hreflang]`).
- **bi**: nút VI/EN là `button[data-switch-lang]`; nội dung dùng class `.vi-only` / `.en-only` (CSS ẩn theo `html[lang]`). Thuộc tính `data-title-vi/en`, `data-desc-vi/en` trên `<html>` để đổi tiêu đề & mô tả.
- Liên kết từ trang bi tới sản phẩm pair có `data-href-vi` / `data-href-en`, JS đổi theo ngôn ngữ.
- Lựa chọn lưu `localStorage['yomi-lang']` (đọc thêm khoá cũ `gm_landing_lang`, `aa_landing_lang`, `yomi-project-lang`, `yh-lang`). Trang bi nhận `?lang=en|vi`. Trang pair tự ghi ngôn ngữ của nó vào storage khi mở.

## CSS / JS

- `assets/yomi.css` (≈850 dòng): font Be Vietnam Pro tự lưu trữ → token sáng/tối → màu nhấn từng sản phẩm (`.p-hub`, `.p-aa`…) → khung → nút → hero/page-head → thành phần chung → phần riêng từng sản phẩm (mục 9–12, chọn theo `.p-xxx` khi trùng tên class) → footer → responsive → print.
- `assets/yomi.js`: ngôn ngữ, chế độ sáng/tối (`localStorage['yomi-theme']`), menu điện thoại, nút lên đầu, `window.toggleLanguage()` tương thích cũ. Chạy trong `<head>` để đặt lang/theme trước khi vẽ.
- Script riêng: `assets/site.js` (YomiHub: tìm trong hướng dẫn, SHA-256, gợi ý ngôn ngữ), `game-mod/assets/gm.js` (GitHub Releases API, Kho Extension từ `extensions.json`, nút chép), `yomi-office/assets/office.js` (số phiên bản mới nhất).
- Đã gỡ (02/12/2026): `site.css`, `aa.css`, `aa.js`, `gm.css`, `office.css`, `yomi-project.css`, `yomi-project.js`.

## WordPress (yomihubproject.wordpress.com)

- WordPress.com gói Free: **không chạy JS, không nạp CSS riêng, lọc `<style>`** → mọi style phải nội tuyến.
- `tools/wp_export.py` đọc `assets/yomi.css`, tính sẵn biến màu (chế độ sáng) và `color-mix()`, ghi vào `style="…"`; tách trang bi thành 2 bản; đổi liên kết nội bộ sang đường dẫn WordPress; dựng sẵn Kho Extension; bỏ phần chỉ chạy bằng JS. Kết quả: `wp-export/**.html`, mỗi tệp là một khối `<!-- wp:html -->`.
- `NO_HUB = {'aa','office'}`: bản WordPress của Tử Vi và Office không có liên kết tới YomiHub (quy ước cũ, giữ nguyên tới khi chủ dự án đổi).

### Bảng ID trang WordPress (dùng để cập nhật, KHÔNG tạo mới)

| Phần | Tiếng Việt (ID: đường dẫn) | English |
|---|---|---|
| YomiHub | 4 `/` · 5 `/tai-ve/` · 6 `/huong-dan/` · 7 `/chinh-sach-quyen-rieng-tu/` | 8 `/en/` · 9 `/en-download/` · 10 `/en-guide/` · 11 `/en-privacy/` |
| Tử Vi | 53 `/tu-vi-ung-dung/` · 55 `tai-xuong/` · 56 `huong-dan/` · 57 `chinh-sach-quyen-rieng-tu/` | 58 `/applied-astrology/` · 59 `download/` · 60 `guide/` · 61 `privacy/` |
| Office | 9101 `/yomi-office/` · 9102 `tai-xuong/` · 9103 `huong-dan/` · 9104 `chinh-sach-quyen-rieng-tu/` | 9111 `/yomi-office-en/` · 9112 `download/` · 9113 `guide/` · 9114 `privacy/` |
| Game Mod | 9172 `/game-mod/` · 9173 `tai-ve/` · 9174 `huong-dan/` · 9175 `chinh-sach-quyen-rieng-tu/` · 9176 `tac-gia/` | 9177 `/game-mod-en/` · 9178 `download/` · 9179 `guide/` · 9180 `privacy/` · 9181 `credits/` |
| Yomi-Project | 9123 `/yomi-project/` · 9125 `/yomi-project/lien-ket/` | 9124 `/yomi-project-en/` · 9126 `/yomi-project-en/links/` |

Trang 1 (`about`, nháp) là trang mặc định của WordPress, không dùng.
