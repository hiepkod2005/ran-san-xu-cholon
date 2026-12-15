# Rắn Săn Xu – Ghi chú bàn giao cho team dev

Người nhận: Tuấn Anh (đưa game vào App Chợ Lớn).

Web game rắn kiểu .io dành cho Điện Máy Chợ Lớn, chạy **bên trong App Chợ Lớn** (người chơi đã đăng nhập). Người chơi lái rắn Xoài ăn mồi, ăn rắn nhỏ hơn để lên Lv. Hết giờ thì vào **màn đấu boss**: Lv lớn hơn boss là thắng. Có 20 boss; boss mốc 5, 10, 15, 20 thưởng **Xu Chợ Lớn**, các boss còn lại thưởng Trứng (tiền trong game). Không quảng cáo, không voucher.

**Chơi thử (GitHub Pages, bản có nút test):** https://hiepkod2005.github.io/ran-san-xu-cholon/

**Link Netlify (bản có nút test):** https://profound-squirrel-680d22.netlify.app

## Trong repo này có gì
| File | Dùng để |
|---|---|
| `app/index.html` | Game hoàn chỉnh, 1 file duy nhất (CSS, JS, ảnh WebP nhúng sẵn, khoảng 1,1 MB). **Đây là file đưa lên server / webview. Không có nút test.** |
| `index.html` | Cùng game, có thêm dòng nút test ở Trang chủ (Đầy lượt, +5.000 Trứng, Qua boss, Ngày mới, Xóa dữ liệu). Chỉ cho tester/QA, không đưa lên App. Đây là bản chạy trên GitHub Pages và Netlify. |
| `banner/banner-the-game-750x500.png` (và bản 1500×1000) | **Banner thẻ game trên App**, làm bằng ChatGPT cùng bộ với banner các game khác (nhãn Điện Máy Chợ Lớn, tên game to nhất, slogan, nút CHƠI NGAY, rắn Xoài và boss Thần Rắn, Xu Chợ Lớn). |
| `icon/` | Icon 192/512px, apple-touch-icon 180px, ảnh chia sẻ `og-image.jpg` 1200×630. `index.html` đã trỏ tới; thiếu thì game vẫn chạy. |
| `src/` | Mã nguồn: `src.html` (có chỗ giữ ảnh `%%...%%`), `img/*.webp` (ảnh đã nén), `build.py` (nhúng ảnh ra file chạy). Xem `src/README.txt`. |
| `assets/boss/` | 20 chân dung boss đã cắt rời, nền trong suốt (`boss-01.png` … `boss-20.png`). |
| `assets/cach-choi/` | 4 tranh minh họa Cách chơi (ChatGPT), nền trong suốt. |
| `assets/giao-dien/` | Ảnh đã nén dùng trong game (logo, linh vật, nền, cảnh kết quả, thân rắn, Xu). |
| `HUONG-DAN-CHAY-THU.txt` | Cách đưa lên server / chạy thử. |

## Thẻ game trên App
- Tiêu đề: **Rắn Săn Xu** · Mô tả gợi ý: "Săn boss, phá kỷ lục, nhận Xu Chợ Lớn" · Nút: **Chơi ngay**. Bấm thẻ thì mở `index.html` toàn màn hình.
- Ảnh thẻ: `banner/banner-the-game-750x500.png` (bản nét gấp đôi: `banner-the-game-1500x1000.png`). Slogan trên banner: "Săn boss, nhận Xu mỗi ngày".
- Nên gắn `window.ChoLonApp` vào webview, game dùng 3 hàm: `close()`, `share({title})`, `openUrl(url)`.

## Luật chơi
- **Điều khiển**: giữ và kéo ngón tay để lái (cần điều khiển ảo). **Tăng tốc**: chạm 2 lần liên tục (trong 0,32 giây) hoặc bấm nút **LAO**. Chạy nhanh 1,1 giây, hồi 5 giây, hai cách dùng chung thời gian hồi.
- **Lv**: mọi rắn vào trận ở khoảng Lv10. Ăn mồi được cộng Lv lẻ (cộng dồn phần thập phân), trứng vàng cộng gấp 3 và +10 Trứng.
- **Cắn**:
  - Đầu mình chạm **đầu** rắn nhỏ hơn: ăn cả con, +6% Lv của nó, thân nó rơi thành **xác** (tổng 30% Lv).
  - Đầu mình chạm **thân** rắn nhỏ hơn: nó mất phần đuôi phía sau chỗ cắn, phần đó rơi thành xác (35%).
  - Đầu mình chạm **đầu** rắn lớn hơn: mình chết, thua trận (không vào màn đấu boss).
  - Đầu mình tông **thân** rắn lớn hơn: **choáng 0,85 giây** (bật ngược, không lái được, có sao vàng xoay quanh đầu).
  - 3 giây đầu trận người chơi được bảo vệ.
- **Xác rắn**: khối mềm, méo, màu nhạt, tồn tại 22 giây. Xác rơi từ chính mình phải chờ 1,2 giây mới nhặt lại được.
- **NPC**:
  - 18 con lúc vào trận. Sân nở rộng dần theo rắn của mình (khoảng 1,5 lần ở Lv cao) và NPC thêm dần, tối đa 28 con.
  - Luôn giữ vài con **lớn hơn người chơi** 15–50%: 0 con ở chặng 1, 1 con ở chặng 2–3, 2 con ở chặng 4–9, 3 con từ chặng 10. Con được làm to luôn là con ở xa người chơi.
  - NPC lớn đi săn con nhỏ hơn, kể cả người chơi: có **sừng đỏ, mày giận, quầng đỏ và bong bóng 😈**.
  - NPC bị người chơi rượt thì chạy và lao nhanh, **khóc** (nước mắt chảy + bong bóng 😭). NPC bị cắn mất đuôi cũng khóc 1,8 giây.
  - NPC có mặt hài ngẫu nhiên, tên Việt ngắn và vui (32 tên trong `BOT_NAMES`).
- **Boss**:
  - Chạy vòng ngoài hàng rào, không vào sân, luôn bám theo hướng người chơi. Không cắn được ai.
  - Mũi tên ở mép màn hình chỉ vị trí boss (có hình boss, chuyển xanh khi người chơi lớn hơn boss).
  - Boss nói khiêu khích ở khung nhỏ góc dưới trái: câu riêng lúc vào trận, rồi khoảng 13–19 giây một câu. Còn chen thêm khi người chơi ăn rắn, mất đuôi, vượt Lv boss và lúc còn 10 giây. Danh sách câu: `BOSS_LINE`, `TAUNT`.
- **Màn đấu boss**:
  - Vào khi hết giờ, hoặc khi người chơi bấm **ĐẤU NGAY** (nút xanh hiện khi Lv lớn hơn boss).
  - Hai con lao vào nhau, Lv hai bên tụt đều trong khoảng 2,8 giây, bên về 0 trước là thua.
  - Trong lúc đấu, bấm liên tục để **tiếp sức** tối đa +10% Lv.
  - Đấu sớm được thưởng thêm 4 Trứng mỗi giây còn lại.

## 20 boss (Lv / thời gian trận)
| Chặng | Boss | Lv | Giây | Thưởng |
|---|---|---|---|---|
| 1 | Mối Mập | 30 | 80 | Trứng |
| 2 | Giun Xoắn | 55 | 83 | Trứng |
| 3 | Lươn Lẹo | 85 | 85 | Trứng |
| 4 | Trăn Ú | 125 | 88 | Trứng |
| 5 | Gai Góc | 180 | 90 | **300 Xu** |
| 6 | Rảnh Rang | 250 | 93 | Trứng |
| 7 | Sọc Dưa | 300 | 95 | Trứng |
| 8 | Lục Lọi | 350 | 98 | Trứng |
| 9 | Râu Ria | 390 | 100 | Trứng |
| 10 | Vua Ham Ăn | 440 | 103 | **400 Xu** |
| 11 | Tập Gym | 490 | 105 | Trứng |
| 12 | Trùm Xóm | 540 | 108 | Trứng |
| 13 | Đại Ca Hẻm | 580 | 110 | Trứng |
| 14 | Thánh Ăn Vặt | 630 | 113 | Trứng |
| 15 | Chủ Chợ Đêm | 680 | 115 | **600 Xu** |
| 16 | Bún Bò Thần | 730 | 118 | Trứng |
| 17 | Rắn Vũ Trụ | 780 | 120 | Trứng |
| 18 | Chảo Chống Dính | 830 | 120 | Trứng |
| 19 | Mì Gói Đen | 880 | 120 | Trứng |
| 20 | Thần Rắn Chợ Lớn | 930 | 120 | **700 Xu** |

- Xu boss mốc chỉ nhận **lần đầu** hạ boss đó (`S.xuGot`). Tổng 2.000 Xu cho cả game.
- Thắng thì mở chặng kế tiếp. Hạ hết 20 boss thì hiện popup "Phá đảo", chơi tiếp vẫn đánh boss cuối để kiếm Trứng.
- Độ khó chỉnh qua: `PELK` (độ bổ của mồi), `pelValue()`, `BOTG` (NPC tự lớn), số con lớn hơn trong khối "luôn có vài con lớn hơn mình", tỉ lệ xác trong `eatSnake` / `cutTail`.

## Trứng, nâng cấp, tủ đồ
- **Trứng sau trận** = Lv cao nhất × 1,2 + 15 × số rắn ăn được + 10 × trứng vàng + thưởng hạng (1: 300, 2: 200, 3: 120, còn lại 50). Thắng boss cộng thêm 300 + 60 × số chặng, cộng thưởng đấu sớm.
- **Nâng cấp** (`UPS`):
  - **Sức Ăn**: +5% Lv mỗi miếng, tối đa 20 cấp. Giá 200 × 1,2^cấp.
  - **Tốc Độ**: +5% mỗi cấp, tối đa 10. Giá 150 × 1,3^cấp.
  - **Nam Châm**: hút mồi xa thêm 15% mỗi cấp, tối đa 10. Giá 120 × 1,3^cấp.
- **Tủ đồ** (`COLORS`, `FACELIST`, `HATLIST`):
  - 6 màu da: Xoài miễn phí, Cốm 600, Dâu 600, Chanh 900, Biển 900, Socola 1.500.
  - 7 mặt hài: Hiền khô miễn phí, Răng thỏ 300, Mắt lé 400, Lè lưỡi 400, Ngái ngủ 400, Ria mép 500, Kính râm 700.
  - 5 mũ: Lá non miễn phí, Nón tiệc 500, Bông hoa 500, Nón lá 600, Vương miện 1.200.
  - Xem trước ghép từ ảnh thân rắn + đầu mặt hài + mũ. Màu da đổi bằng CSS filter (`HUEF`).
- **Đặt tên**: bấm ô tên ở Trang chủ, tối đa 12 ký tự, lọc ký tự `< > " ' & \``. Tên hiện trên đầu rắn, màn đấu và bảng xếp hạng.
- **Kỷ lục**: Lv cao nhất từng đạt (`S.best`). Hiện ở Trang chủ và màn kết quả (huy hiệu "KỶ LỤC MỚI").

## Lượt chơi và Xu
- Mỗi trận tốn 1 lượt. +5 lượt mỗi ngày, cộng dồn tối đa 10.
- **Chia sẻ** game: +2 lượt (1 lần/ngày). **Ghé fanpage** Điện Máy Chợ Lớn 10 giây: +1 lượt (1 lần/ngày), **không yêu cầu bấm thích** (Facebook cấm thưởng cho lượt thích). Không có mục đánh giá App.
- Xu tối đa **2.000 Xu/ngày/tài khoản**, tính chung các game ĐMCL. Xu chỉ nhận, không tiêu. Ví Xu chỉ để xem.

## Màn hình
- **Trang chủ**:
  - logo, ô Xu / Trứng / Lượt (bấm Lượt để nhận thêm), ô tên + kỷ lục;
  - rắn Xoài theo đồ đang mặc, tự co theo khoảng trống còn lại (màn quá thấp thì ẩn) để không che giao diện;
  - thẻ boss gọn: hình boss, chặng, tên, Lv cần đạt, phần thưởng; bấm thẻ mở Bản đồ boss;
  - thanh Xu hôm nay;
  - dưới cùng là Tủ đồ, **CHƠI NGAY**, Nâng cấp. Phần giữa cuộn được nên các nút này luôn ở đáy.
- **Cách chơi** (tự hiện trước trận đầu, mở lại được): 4 tranh minh họa, mỗi tranh 1 câu ngắn (Kéo để lái · Chạm 2 lần: lao / Ăn rắn nhỏ hơn / Né đầu rắn to / Lớn hơn boss là thắng) và dòng "Boss 5 · 10 · 15 · 20 có Xu". Nút Vào trận dính đáy popup.
- **Popup**: nội dung dài thì cuộn bên trong, nút chính luôn dính đáy popup và giữ nguyên cỡ.
- **Bản đồ boss**: 20 chặng từ dưới lên, mở ra ở chặng hiện tại.
- **Kết quả trận**:
  - ảnh minh họa (thắng / thua boss / bị ăn), kỷ lục;
  - thẻ boss;
  - bục 1–2–3 có tên và Lv, danh sách hạng 4–10 có Lv. Người chơi ngoài top 10 thì thêm dòng của mình;
  - phần thưởng.
- **Nút hành động chính luôn dính đáy màn hình**: CHƠI NGAY (Trang chủ), Đánh boss tiếp / Chơi lại (Kết quả), Đánh [boss] (Bản đồ và Nâng cấp), Mua / Dùng (Tủ đồ).
- **HUD trong trận**: số rắn đã ăn, đồng hồ, hạng, nút tạm dừng, thanh "Bạn x / boss y", khung boss nói, nút LAO.

## Môi trường chạy (quy ước chung các game ĐMCL)
- **Khóa trình duyệt ngay từ lúc mở game**: không cuộn trang, không nảy, không phóng to, không kéo về trang trước. Chỉ các vùng danh sách (Trang chủ, bản đồ, tủ đồ, nâng cấp, kết quả) cuộn được bên trong.
- Nút quay lại của hệ thống: đang mở popup thì đóng popup; đang chơi thì tạm dừng; màn phụ thì về Trang chủ; ở Trang chủ thì hỏi "Thoát game?".
- Ẩn app hoặc chuyển tab thì game tự tạm dừng.
- Vòng lặp game có chốt an toàn: một khung hình lỗi thì bỏ qua và chạy tiếp; nếu trình duyệt ngừng cập nhật khung hình thì có bộ chạy dự phòng; đếm ngược 3-2-1 chạy theo đồng hồ thật.
- Thoát game: gọi `ChoLonApp.close()` nếu App có hàm này, nếu không thì `history.go(-2)`.
- Điện thoại: toàn màn hình. Màn hình lớn: khung dọc rộng tối đa 440px ở giữa.
- Font Baloo 2 tải từ Google Fonts; không có mạng thì dùng font hệ thống. Không gọi API nào khác.

## Việc cần nối với App (bản demo giả lập bằng localStorage, key `ransanxu-cholon:v1`)
| Việc | Bản demo | Bản thật |
|---|---|---|
| Cộng Xu boss mốc | `giveXu()` trong `endRound()`, `XU_AT`, `S.xuGot` | Server cộng Xu, mỗi boss mốc chỉ 1 lần, kiểm tra tối đa 2.000 Xu/ngày (giờ Việt Nam, chung các game). Không tin số Xu từ client |
| Lượt chơi | `S.lives`, +5/ngày trong `dayCheck()`, tối đa 10 | Server cấp và trừ lượt |
| Tiến độ, Trứng, nâng cấp, tủ đồ, kỷ lục, tên | `S.stage`, `S.eggs`, `S.up`, `S.own`, `S.use`, `S.best`, `S.nick` | Lưu theo tài khoản để đổi máy không mất |
| Chia sẻ +2 lượt | `ChoLonApp.share()` nếu có, không thì `navigator.share` | Nối chức năng chia sẻ của App, chia sẻ xong mới cộng (1 lần/ngày) |
| Ghé fanpage +1 lượt | Popup đếm 10 giây (`visit()`), có chỗ gọi `ChoLonApp.openUrl` | Mở fanpage trong App, quay lại sau ≥10 giây mới cộng (1 lần/ngày) |
| Thoát game | `ChoLonApp.close()` nếu có | Gọi hàm đóng webview của App |

**Nút test chỉ có trong `index.html` ở gốc repo**: Đầy lượt, +5.000 Trứng, Qua boss, Ngày mới, Xóa dữ liệu. `app/index.html` không có các nút này.

## Đã kiểm tra (14/12/2026, Chrome giả lập 320×568, 360×640, 390×844, 460×660)
- Mọi màn: Trang chủ, đặt tên, Tủ đồ (3 tab), Nâng cấp, Bản đồ, nhận lượt, cách chơi, trong trận, tạm dừng, đấu boss, kết quả thắng và thua.
- Máy tự chơi trọn trận ở chặng 1, 2, 5, 10, 20, kiểm từng khung hình: không có giá trị lỗi (NaN), số NPC và mồi không tăng vô hạn, kết thúc trận và cộng Trứng/Xu đúng.
- Vào trận từ Trang chủ, Bản đồ và Nâng cấp; giả lập trình duyệt ngừng khung hình thì game vẫn chạy tiếp.
- Chạm 2 lần liên tục kích hoạt tăng tốc.
- Popup Cách chơi trên màn nhỏ: nút Vào trận đủ cỡ, bấm vào trận được.
- Không có lỗi JavaScript.

## Cần kiểm tra trên máy thật / còn mở
- Cảm giác lái, chạm 2 lần tăng tốc và tốc độ khung hình trên máy Android cấu hình thấp (sân có tới 28 NPC và vài trăm mồi).
- File 1,1 MB vì nhúng ảnh. Nếu tải chậm trong App thì có thể tách ảnh ra file riêng (`src/img/`) thay vì nhúng.
- Biểu tượng 😭 / 😈 dùng emoji hệ thống nên iPhone và Android nhìn hơi khác nhau.

> Ảnh gốc PNG khổ lớn làm bằng ChatGPT (khoảng 30 MB) không đưa lên repo; có trong gói zip bàn giao.
