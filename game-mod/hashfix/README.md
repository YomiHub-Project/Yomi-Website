# Bảng hash cộng đồng / Community hash tables

Yomi-Game Mod Launcher 0.0.6+ tải `https://yomihub-project.github.io/Yomi-Website/game-mod/hashfix/<id>.csv` (lưu tạm 24 giờ) và gộp với
`hashFixes` trong manifest extension. Tệp dùng cho **Sửa skin sau cập nhật game** (đổi `hash = <cũ>` thành `<mới>` trong .ini của mod,
có sao lưu `.yomi.bak`).

| id | Game |
|---|---|
| gi | Genshin Impact |
| hi3 | Honkai Impact 3rd |
| hsr | Honkai: Star Rail |
| wuwa | Wuthering Waves |
| zzz | Zenless Zone Zero |
| ef | Arknights: Endfield |
| tof | Tower of Fantasy |

Định dạng: `old_hash,new_hash,ghi chú` — mỗi dòng một cặp, 8 ký tự hex chữ thường; dòng bắt đầu bằng `#` là chú thích.
Đóng góp: tạo pull request sửa tệp `game-mod/hashfix/<id>.csv`, ghi nguồn (bản cập nhật game, công cụ/cộng đồng đã thu thập hash).

(0.0.6, 29/11/2026: các bảng mới có phần đầu, chưa có cặp hash nào — đang chờ dữ liệu cộng đồng.)
