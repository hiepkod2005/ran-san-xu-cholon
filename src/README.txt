MÃ NGUỒN RẮN SĂN XU

- src.html : toàn bộ game (HTML + CSS + JS, không cần build tool). Các ảnh được để chỗ bằng %%XU%% và %%A_...%%.
- img/     : ảnh WebP đã nén (logo, linh vật, nền, 3 cảnh kết quả, 4 tranh Cách chơi, 20 boss, 8 icon, 7 mặt hài, 5 mũ, thân rắn).
- xu.b64   : ảnh Xu Chợ Lớn (dạng base64), cùng ảnh với Gắp Xu Chợ Lớn.
- build.py : nhúng ảnh vào src.html, xuất ra index.html (bản có nút test).

Xuất lại file chạy:
  cd src
  python3 build.py
  -> ra src/index.html (bản có dòng nút test ở Trang chủ).
  Bản đưa lên App: xóa khối <div class="demo" aria-label="Nút test">...</div> trong file vừa xuất.

Chỗ sửa nhanh trong src.html:
- Tên boss, câu nói boss : BOSS_NAMES, BOSS_LINE, TAUNT
- Lv boss, thời gian trận : const BOSS=... (lv, time)
- Xu boss mốc             : XU_AT
- Lượt, giới hạn Xu       : LIFE_DAY, LIFE_MAX, XU_CAP
- Độ khó                  : PELK, pelValue(), BOTG, NBOT, NBOTMAX, ARENA0
- Nâng cấp, tủ đồ          : UPS, COLORS, FACELIST, HATLIST
- Tên NPC                 : BOT_NAMES
- Chạm 2 lần tăng tốc      : LASTTAP (ngưỡng 320 ms)
