# 03 · Khi một ứng dụng ra bản mới

Website không có bước build bắt buộc; "phát hành" = sửa số phiên bản/tên tệp/dung lượng rồi push. Sau mỗi lần sửa: `build_site.py --check` → `wp_export.py` → push → cập nhật WordPress (tệp 02).

| Sản phẩm | Phiên bản hiện tại (02/12/2026) | Tệp cần sửa |
|---|---|---|
| YomiHub | 0.7.0 (11/12/2026) | `download.html`, `en/download.html` (tên tệp, SHA-256), mục "Có gì mới" ở `index.html`, `en/index.html` |
| Tử Vi | v0.0.7 | `applied-astrology/download.html` (12 link `releases/download/v<ver>/…`), nút tải ở `applied-astrology/index.html` |
| Office | v0.1.8 (25/11/2026) | `yomi-office/download.html`, `yomi-office/en/download.html`, huy hiệu ở 2 trang chủ |
| Game Mod | v0.0.9 | `game-mod/download.html` + `game-mod/assets/gm.js` (phiên bản dự phòng, tên tệp `YomiGameModLauncher-<ver>-…`), dòng phiên bản ở `game-mod/index.html`, `guide.html` |
| Tất cả | – | huy hiệu phiên bản ở `projects/index.html` và `links/index.html` (cả ô chọn nhanh) |

## Kho Extension Game Mod (`game-mod/extensions.json`)

- 14 extension (cập nhật 2026-12-01): gi, hi3, hsr, wuwa, zzz, ef, tof (3Dmigoto) · ba, pgr, ag, sds, gta5, w3, lol (thay tệp asset).
- Bản extension mới: tăng `version` trong repo `*-Mod-Tool-Yomi` → tăng đúng `version` đó trong `extensions.json` + đổi `updated`.
- Game mới: repo `<Tên-Game>-Mod-Tool-Yomi`, logo `game-mod/icons/<id>.png` (128 px, ≤ 512 KB), thêm mục `extensions[]`, **sửa luôn** con số "14" ở: thông báo dự phòng + mô tả SEO `game-mod/guide.html`, trang chủ Game Mod, README, trang Giới thiệu/Liên kết.
- Bản WordPress dựng sẵn danh sách extension từ tệp này khi chạy `wp_export.py` → nhớ xuất lại và cập nhật trang 9174/9179.

## Bảng tác giả Game Mod (`game-mod/credits.html`)

- Có đánh dấu `<!--CREDITS-->`: phần bảng có thể được công cụ ở repo Yomi-Game-Mode sinh lại – giữ nguyên dấu này.
