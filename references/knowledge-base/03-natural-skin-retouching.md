# 03 — Retouch da tự nhiên (Natural Skin Retouching)

Da thật có lỗ chân lông, nếp nhăn nhỏ và màu sắc không đều. Xóa hết những thứ đó làm người trong ảnh trông giả. Mục tiêu không phải "da mịn" mà là "da đều mà vẫn còn là da": giữ vân da, xóa cái tạm thời, tôn trọng danh tính, làm việc không phá hủy (non-destructive) trên layer riêng.

## Nguyên tắc cốt lõi

- **"The goal is not 'smooth skin'. The goal is even skin that still has skin in it."**
- **Da không đều thường là vấn đề ánh sáng / tông màu, không phải vấn đề vân da** — dodge & burn giải quyết được; blur thì không.
- **Frequency separation (FS) chỉ để sửa tông màu; dodge & burn để sửa ánh sáng.** Nhiều retoucher hiện nay ưu tiên dodge & burn cho phần lớn công việc trên da, chỉ dùng FS cho những vùng loang màu cụ thể và ở opacity giảm — FS "rất dễ lạm dụng".
- **Làm việc ở 100%, kiểm tra thường xuyên ở fit-to-screen.**

## Quy trình chuẩn (Photoshop)

1. **Chuẩn bị:** chỉnh xong file RAW trước (exposure, white balance, màu). Không bao giờ retouch da trên file mà sau đó còn định đẩy thêm một stop nữa. Làm việc ở 16-bit nếu được. Nhân đôi background (Ctrl/Cmd+J), giữ bản gốc nguyên vẹn.
2. **Bước 1 — Dọn khuyết điểm (trước frequency separation):** tạo layer trống mới "Spots"; Spot Healing Brush (J), Sample All Layers, Content-Aware; **click từng điểm, không kéo**, brush chỉ lớn hơn khuyết điểm một chút. Gần đường hàm / chân tóc nơi healing dễ lem, dùng Clone Stamp 100% opacity, cạnh mềm, lấy mẫu da sạch gần đó. Giữ nốt ruồi, tàn nhang, nốt ruồi duyên, sẹo.
3. **Bước 2 — Frequency separation (FS):** stamp visible (Ctrl/Cmd+Alt/Option+Shift+E), nhân đôi hai lần — layer dưới là "Low", layer trên là "High".
   - **Low:** Filter > Blur > Gaussian Blur — tăng dần đến khi khuyết điểm / mảng tông màu biến mất nhưng hình dáng mặt vẫn đọc được. **Ảnh 24 MP toàn thân thường 4–8 px; headshot cận thường 10–15 px.** Không có con số cố định: "blur đủ để vân da biến mất hoàn toàn, nhưng dừng trước khi cạnh môi / mắt bị mềm đi".
   - **High:** Image > Apply Image — 8-bit: Layer = Low, Blending = Subtract, Scale = 2, Offset = 128, Invert không tick; 16-bit: Blending = Add, Offset = 0, Invert có tick. Đặt blend mode của High là **Linear Light**. Ảnh phải trông y hệt như trước khi tách.
   - Gom hai layer vào một group.
   - *FS là gì:* Low = màu + tông, không có chi tiết; High = lỗ chân lông, tóc, nếp nhăn nhỏ, không có màu. Sửa màu loang trên Low trong khi vân da trên High vẫn nguyên vẹn.
4. **Bước 3 — Layer Low (quyết định 90% vẻ tự nhiên):** Lasso, feather 5–15 px, khoanh lỏng một vùng loang màu (má đỏ, quầng mắt xám-xanh, trán không đều), Filter > Blur > Gaussian Blur đến khi mảng màu hòa vào tông xung quanh. Không mất chút vân da nào. Giữ vùng chọn nhỏ, đi theo hình dáng mặt. Cách khác: Mixer Brush Wet 20%, Load 20%, Mix 60%, Sample All Layers tắt, nét cọ ngắn đi theo đường nét mặt, không bao giờ cọ ngang qua đường nét.
5. **Bước 4 — Layer High (rất tiết kiệm, chỉ sửa vân):** Clone Stamp, Current Layer, Normal, 100% opacity, hardness ~50%; lấy mẫu vùng da có kích thước / hướng lỗ chân lông tương tự; tô lên nếp nhăn gắt, da khô, tóc con, mép râu. Giảm, không xóa. "Nếu thấy mình làm nhiều trên layer High, vấn đề có thể là tông màu — đáng ra phải sửa ở layer Low."
6. **Bước 5 — Dodge & burn:** layer xám 50% ở chế độ Soft Light, brush mềm **opacity 2–5%, hardness 0%, flow ~20%**; màu trắng để làm sáng đốm tối / hố bóng / quầng mắt, màu đen để tối các điểm bóng dầu / đốm sáng. Làm nhiều lượt nhẹ chồng lên nhau. Stack kiểm tra: thêm tạm một adjustment Black & White + một Curves tương phản cao lên trên cùng để lộ các mảng loang còn sót, rồi tắt đi.
7. **Bước 6 — Giữ vân da / kiểm tra thực tế:** giảm opacity của group FS xuống **70–85%** ("instantly more believable" — trông thật ngay lập tức); stamp visible, Filter > Noise > Add Noise **1–3% Gaussian, Monochromatic** để da đã retouch khớp với grain của khung hình; tùy chọn sharpen bằng High Pass 1–2 px, Soft Light, 30–50%, chỉ mask lên mắt / môi / tóc. Bài kiểm tra 3 giây ở fit-to-screen: còn giống người đó không? Bật/tắt before-after — cảm giác như ánh sáng tốt hơn hay như một cái filter? Kiểm tra mũi / trán (da nhựa lộ đầu tiên ở đó) và vùng chuyển tiếp sang cổ / vai (mặt đã retouch + cổ chưa retouch là dấu hiệu lộ rõ nhất).

**Phân tầng theo khối lượng (thực tế):** gallery / ảnh candid — chỉ chỉnh global trong Lightroom, tính bằng giây; ảnh chân dung / cặp đôi — spot healing + dodge & burn macro nhẹ, 2–4 phút; ảnh bìa album / ảnh hero — FS đầy đủ + dodge & burn micro, 10–25 phút.

## Dấu hiệu da nhựa và cách tránh

- **Dấu hiệu da nhựa (over-retouched / plastic skin):** không còn lỗ chân lông, không còn nếp nhăn nhỏ, da như tượng sáp / nhân vật game; mặt phẳng, không còn độ rơi của ánh sáng; quầng mờ mềm vắt qua đường hàm / cánh mũi / mép môi do blur tràn qua cạnh; mặt mịn hơn hẳn cổ / tay; điểm highlight bóng trên mũi / trán bị xóa sạch.
- **Nguyên nhân:** Gaussian Blur trên layer đã gộp (phá cả tông lẫn vân cùng lúc); blur quá mạnh layer Low (da bị lem, nhựa — "heavy blurring of the low-frequency layer creates smeared, plastic skin"); làm nhiều trên layer High; làm việc ở zoom 300% rồi quên mất kích thước cuối; giao ảnh ở 100% cường độ trong khi 75% đã trông thật.
- **Cách tránh:** dùng FS thay vì blur; dùng dodge & burn thay vì làm mịn; giữ lại nhiều vân da hơn mức mình nghĩ là cần; giảm group FS xuống 70–85%; thêm grain trở lại (1–3%); kiểm tra ở fit-to-screen và ở 100%.

## Lỗi thường gặp

- Blur trực tiếp lên da thay vì tách tần số — mất cả tông lẫn vân.
- Blur layer Low quá mạnh → da lem, nhựa.
- Làm nặng trên layer High thay vì sửa tông ở layer Low.
- Chỉnh ở zoom lớn rồi không kiểm tra lại ở kích thước thật.
- Để nguyên 100% cường độ retouch — giảm xuống 70–85% sẽ thật hơn.
- Quên vùng cổ / vai: mặt mịn, cổ còn nguyên là dấu hiệu lộ rõ nhất.

## Áp dụng cho skill portrait-enhance

- Chuẩn đẹp của skill (ảnh 2) yêu cầu da tự nhiên, có vân thật, không bóng kiểu sáp — đúng nguyên tắc của chủ đề này: giữ lỗ chân lông thấy được ở 100%, không làm mịn da kiểu sáp.
- Skill tuyệt đối không làm thon mặt, không làm mịn da, không làm trẻ hơn; mọi thao tác trên da chỉ được làm đều tông / sáng nhẹ, theo đúng tinh thần "da đều mà vẫn còn là da".
- Khi kiểm tra kết quả: soi ở 100% (mắt, mũi, môi, vân da) và ở fit-to-screen (còn giống người đó không, có giống filter không) trước khi gửi cho user.

## Nguồn

- https://www.digitalweddingpro.com/how-to-retouch-skin-in-photoshop-without-the-plastic-look-the-frequency-separation-method/
- https://www.photoshoptutorial.com/posts/frequency-separation-in-photoshop-how-to-retouch-skin-without-destroying-texture/
- https://www.diyphotography.net/skin-retouching-technique-frequency-separation/
- https://www.hsmuniversity.org/us/course/phot-202-digital-darkroom-and-retouching/lesson-8-portrait-retouching
