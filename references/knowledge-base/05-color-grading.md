# 05 — Color Grading cho chân dung (Color Grading)

Color grading cho chân dung gồm hai bước tách biệt: sửa màu cho đúng trước (color correction), rồi mới grade sáng tạo sau. Da người là "màu ghi nhớ" (memory colour) — người xem tha thứ cho màu nền bị grade mạnh, nhưng da sai màu thì nhìn là thấy hỏng.

> Lưu ý chung: các con số trong file này là điểm khởi đầu, không phải luật cứng — chúng thay đổi theo độ phân giải, loại file và chủ thể. Các con số chính xác từ Frame & Focal đã được đánh dấu là không kiểm chứng được nên không đưa vào file này.

## Nguyên tắc cốt lõi

- **Sửa trước, grade sau.** Color correction không phải để ảnh "trông đẹp" — mà là xác lập sự thật về màu trước khi làm bất cứ thứ gì sáng tạo. Grade trên một ảnh còn ám màu thì mọi quyết định sau đều bị đánh giá sai.
- **Da là memory colour:** mọi tông da người đều nằm trong một dải hue hẹp, khoảng **15–35°** (vùng cam-đỏ), khác nhau chủ yếu ở saturation và luminance. Grade nào giữ da trong dải này thì trông có chủ đích; da bị đẩy sang xanh lá hoặc magenta thì trông như hỏng.
- **Vì da là màu cam không di chuyển được, nên đẩy bóng/nền sang teal-cyan (khoảng 180–210°, màu bổ túc của cam) sẽ cho độ tách lớn nhất mà da vẫn nguyên vẹn** — đó là lý do grade orange-teal hiệu quả.
- **Vibrance thay vì Saturation:** Saturation tăng mọi hue đều nhau và nhanh chóng đẩy da sang cam/đỏ; Vibrance nâng các tông nhạt trước, đồng thời bảo vệ vùng da vốn đã bão hòa.
- **Kênh Orange trong HSL là kênh da** (cùng với một phần kênh Red): chỉnh kênh Orange là chỉnh da, không cần động vào màu toàn cục.
- **Kiểm tra bằng số, không chỉ bằng mắt:** mắt sẽ thích nghi sau vài phút nhìn chằm chằm vào ảnh, nên phải đối chiếu số RGB/Lab.

## Quy trình chuẩn

### 1. Trung hòa ám màu trước (neutralise the cast)

1. **Tìm điểm neutral làm mốc:** thẻ xám (grey card), tường trắng mờ (không có specular highlight), lòng trắng mắt (sclera) hoặc mặt dưới của mũi. Tránh dùng quần áo, giấy, bê tông làm mốc — chúng hiếm khi trung tính về mặt quang phổ.
2. **Trong Photoshop:** Curves adjustment, dùng grey-point eyedropper chấm vào điểm neutral; hoặc dùng eyedropper của Levels. **Trong Lightroom:** White Balance eyedropper chấm vào điểm neutral, rồi chỉnh Temperature/Tint.
3. **Kiểm tra bằng số (Info panel, RGB 8-bit):** với da sáng đến trung bình, **R > G > B, khoảng R ~220, G ~185, B ~165** cho da sáng trong ảnh đủ sáng; quan hệ R > G > B vẫn đúng với tông da đậm hơn, chỉ khác giá trị tuyệt đối. "Nếu Blue cạnh tranh với Red thì có gì đó sai." Trong Lab, một vùng neutral phải đọc **a\* ≈ −2 đến +2, b\* ≈ −2 đến +2**.
4. **Kiểm tra bằng cách khử bão hòa tạm thời:** thêm layer Hue/Saturation −100, xem cấu trúc độ sáng (một bên mặt sáng hơn là do ánh sáng hay do ám màu?), rồi xóa layer đó đi.
5. **Ánh sáng trộn (mixed lighting) thì sửa cục bộ, không sửa toàn cục:** đèn huỳnh quang = ám xanh lá, đèn tungsten = ám cam/vàng, nhiều nguồn trộn lẫn làm Auto White Balance bối rối. Dùng Temperature/Tint có mask hoặc Selective Color / Curves theo từng kênh trên vùng bị ảnh hưởng; bảo vệ da bằng mask.

### 2. Grade tự nhiên (natural grade)

1. Di chuyển nhỏ: Saturation toàn cục **−10 đến −15**, Vibrance **+10 đến +15** để khôi phục saturation có chọn lọc.
2. **Kênh Orange HSL:** Saturation **−5 đến −10**, Luminance **+5 đến +15** (làm da sáng hơn, làm dịu vùng highlight ửng đỏ).
3. Quy tắc kênh Orange: Orange Saturation −10 = tự nhiên hơn, bớt ửng đỏ quá mức; Orange Luminance +10 = da sạch, khỏe; Orange Hue hơi âm = da quá vàng chuyển sang hồng. Giữ hầu hết các thao tác HSL trong khoảng **±10**; quá ±50 thì màu vỡ.
4. Sau mỗi bước grade, kiểm tra lại da: R > G > B, hue trong dải 15–35°, không lệch xanh lá/magenta.

### 3. Grade cinematic (ví dụ orange-teal)

1. Nâng shadow **+25–40** (không còn đen tuyệt đối / elevated blacks), giảm highlight **−10–15**, contrast **+15–20**, Clarity/Texture **+5–10**.
2. Colour wheels: shadow đẩy về blue/teal, midtone ấm nhẹ (vàng-cam), highlight ấm cam. Dùng AI masking để bảo vệ da khỏi màu teal ở shadow.
3. HSL: Orange Saturation +5–10 (da glow), Blue/Aqua Saturation −10–20, Yellow Saturation −5; Saturation toàn cục −10–15, Vibrance +10–15. Vignette nhẹ, film grain +5–10.

### 4. Làm màu giàu mà không quá bão hòa

- **Vibrance, không phải Saturation:** khuyến nghị **Vibrance +10% đến +25%, Saturation 0%**.
- Làm việc theo từng kênh HSL, không làm toàn cục; dùng Luminance (độ sáng của từng họ màu) — thanh trượt HSL ít được hiểu rõ nhưng mạnh nhất — thay vì Saturation khi muốn màu giàu hơn.
- Khử bão hòa toàn cục một chút, rồi khôi phục màu có chọn lọc — giàu hơn mà ít lòe loẹt.
- Kiểm tra da sau mỗi lần grade: R > G > B, hue trong dải 15–35°, không lệch xanh lá/magenta.

## Lỗi thường gặp

- **Grading trước khi trung hòa ám màu** — mọi quyết định màu sau đó đều sai mốc; hoặc grade trên file JPEG rồi còn đẩy tiếp.
- Tin Auto White Balance trong ánh sáng trộn (nó giả định có một vật trung tính chủ đạo; da không phải xám trung tính).
- **Saturation toàn cục +20–30** → da cam, đỏ bị clip.
- **Teal tràn lên da** (shadow teal không có mask bảo vệ da) → da xanh xao / ốm yếu.
- Grade cinematic nghiền đen quá mức làm mất chi tiết mắt/vùng tối; hoặc nâng đen quá xa khiến ảnh trông bạc màu, washed-out.

## Áp dụng cho skill portrait-enhance

- Chuẩn đẹp của skill (ảnh 2) chính là "trung hòa trước, grade sau": khử ám vàng để trắng sạch và da trung tính trước, rồi mới tôn màu giàu lên — đúng thứ tự này thì áo trắng không ám vàng và da không bị cam.
- Kênh Orange HSL là công cụ chỉnh da của skill: giảm Orange Saturation và tăng Orange Luminance trong khoảng nhỏ nêu trên để da sạch, khỏe mà vẫn giữ vân thật.
- Dùng Vibrance (+10–25%, Saturation 0%) thay vì Saturation toàn cục, và kiểm tra da bằng quan hệ R > G > B sau mỗi bước — da cam là lỗi mà user đã chê.

## Nguồn

- https://www.learn-retouching.com/posts/why-your-portrait-colors-look-wrong-and-the-correction-workflow-that-actually-fi/
- https://www.rawcut.art/learn/masterclass/chapter-5-chromatic-mastery-hsl-color-grading-calibration
- https://sepiafoto.com/en/guides/restore-old-photo
- https://frameandfocal.com/post-processing/how-quickly-remove-any-color-cast-photoshop-267763
- https://github.com/servanter/ai-magic/blob/HEAD/content/blog/advanced-color-grading-ai-tools-guide-2026.mdx
- https://merserk.com/learn/how-to-enhance-portraits-without-ruining-skin-texture/
- https://www.wannysim.com/en/garden/hsl-and-color-mixer
