# Bảng nhân vật theo hash (Yomi-Game Mod Launcher 0.0.7+)

Ứng dụng tải `<game>.tsv` để hiện cột **Nhân vật** và lọc mod theo nhân vật (ý tưởng: CODER-T101/genshin-mod-manager, MIT).
Định dạng: `hash<TAB>tên<TAB>loại(char|npc|enemy|weapon|bangboo|skin|name)<TAB>phần`, dòng `#` là chú thích.

| Tệp | Nguồn |
|---|---|
| `gi.tsv` | tên tệp trong https://github.com/leotorrez/GI-Model-Importer-Assets |
| `hsr.tsv` | https://github.com/SilentNightSound/SR-Model-Importer-Assets |
| `zzz.tsv` | https://github.com/leotorrez/ZZ-Model-Importer-Assets |
| `hi3.tsv` | https://github.com/SilentNightSound/HI-Model-Importer-Assets + ID skin từ https://github.com/heqyoufree/HonkaiImpactSkinID |
| `sds.tsv` | tên nhân vật từ https://github.com/freevps2021/The-Seven-Deadly-Sins-Datamining |

Chỉ chứa mã hash (dữ kiện kỹ thuật) + tên; không chứa mô hình/texture. Đóng góp: mở PR thêm dòng.
