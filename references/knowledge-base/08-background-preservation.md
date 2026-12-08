# 08 — Background Preservation (Giữ nguyên nền)

Tăng chất lượng ảnh mà nền giữ đúng y nguyên — chỉnh cục bộ bằng mask thay vì chỉnh toàn khung hình.

## Nguyên tắc cốt lõi

- **Local vs global:** slider global tác động mọi pixel cùng lúc; masking phá vỡ giới hạn đó. "A mask in Lightroom is a way of telling the software which pixels you want your adjustments to apply to. Everything outside the mask stays untouched."
- Với AI edit, nguyên tắc tương đương: đừng yêu cầu model generative làm lại toàn khung hình khi chỉ chủ thể cần thay đổi — dùng mask / selection, hoặc chỉnh không-generative, cho nền.
- Mask trong Lightroom là non-destructive — có thể quay lại chỉnh sau.
- Blur nền thật tăng dần theo khoảng cách từ mặt phẳng lấy nét; blur đều cả nền trông như dán ghép.
- Nền phải giữ nguyên nghĩa là từng pixel nền không đổi — không chỉ "trông giống".

## Quy trình chuẩn

### Lightroom / Camera Raw

1. Mở Masking panel (Shift+W / biểu tượng mask) → **Select Subject** — Adobe Sensei AI tạo mask chính xác tới từng pixel trong ~1–2 giây trên file RAW 24 MP; vùng đỏ phủ = vùng được mask.
2. Chỉ chỉnh bên trong mask (exposure, màu, texture, sharpening, noise). Nền hoàn toàn không thay đổi.
3. **Invert mask để chỉnh riêng nền:** Select Subject → Invert → làm tối nền, làm đều tone nền, hoặc làm mịn nền — chủ thể không bị chạm tới.
4. Tinh chỉnh mask: Add / Subtract bằng Brush (tô thêm / bớt vùng nhỏ), Intersect hai mask (ví dụ Linear Gradient ∩ Select Subject để chỉ tác động nền ở một vùng), Luminance Range / Colour Range / Depth Range cho bầu trời, tone da, hoặc depth của iPhone Portrait mode.
5. Làm mịn nền trong Lightroom không phải bằng blur thật mà bằng Clarity / Dehaze / giảm luminance có mask; một công thức trong lab của một tác giả là Clarity −28, Dehaze +12 — coi là điểm khởi đầu, kiểm tra ở 100%.

### Photoshop

1. Nhân đôi layer; Select > Subject → Select and Mask (tinh chỉnh viền tóc, feather 0.5–1 px, decontaminate colours nếu cần).
2. Invert selection để làm việc với nền; áp chỉnh qua **layer mask**, không xóa pixel.
3. Blur nền: Lens Blur / Blur Gallery Field Blur trên layer nền, có mask; tô trên mask để sửa halo ở viền. Giữ blur phụ thuộc khoảng cách: mặt đất gần chủ thể giữ nét hơn, càng xa càng mờ — nếu không trông như dán.
4. Thay nền (chỉ khi được yêu cầu rõ ràng): cắt chủ thể ra layer riêng, giữ layer nền gốc ẩn bên dưới (không xóa), khớp hướng sáng, nhiệt độ màu và phối cảnh của nền mới với chủ thể — nếu không sẽ lộ là ghép.

## Tránh méo / xóa nền

- **Không** dùng prompt generative đổi nền khi không có mask mà nền phải giữ nguyên — model vẽ lại toàn khung hình và sẽ dịch chuyển vật thể, chữ, ánh sáng, hình học (test Neurohive: Gemini vẽ lại cửa chớp và viết lại biển hiệu cửa hàng).
- **Không** áp sharpening, clarity, dehaze, noise reduction hay colour grading global rồi mong nền giữ nguyên — các chỉnh đó mặc định là global; đặt chúng lên mask chỉ-chủ-thể.
- **Không** dùng healing / clone, warp hay liquify gần viền chủ thể mà không zoom vào — đường thẳng nền (khung cửa, đường chân trời) cong thấy rõ; kiểm tra đường thẳng ở 100%.
- **Không** blur nền đều cả khung — blur thật của ống kính tăng theo khoảng cách từ mặt phẳng nét.

## Kiểm tra nền không đổi

- Bật / tắt masked adjustment / layer để so sánh.
- Chuyển qua lại giữa bản gốc và bản đã sửa ở cùng kích thước.
- Kiểm tra cạnh: tóc, kính, tai — phải sạch, không halo, không lem.
- Kiểm tra đường thẳng và chữ trong nền — phải giống hệt từng pixel nếu yêu cầu là "nền không đổi".

## Lỗi thường gặp

- Chỉnh global (clarity, dehaze, sharpening, grading) rồi tưởng nền vẫn nguyên.
- Blur đều toàn bộ nền thay vì blur tăng theo khoảng cách.
- Dùng prompt generative "đổi nền" không mask cho ảnh yêu cầu giữ nền.
- Healing / clone / warp sát viền chủ thể làm cong đường thẳng nền.
- Thay nền mới nhưng không khớp hướng sáng, nhiệt độ màu, phối cảnh với chủ thể.
- Không kiểm tra cạnh tóc / kính / tai ở 100% sau khi mask.

## Áp dụng cho skill portrait-enhance

- Mọi chỉnh sáng, màu, nét trong skill đều phải tách chủ thể và nền bằng mask; không chỉnh global lên ảnh chân dung khi nền cần giữ nguyên.
- Khi cần làm mịn / làm tối nền, invert mask Select Subject và chỉ chỉnh nền — chủ thể không bị chạm tới.
- Kiểm tra cuối luôn gồm bật/tắt mask và so sánh gốc — kết quả ở cùng kích thước, soi cạnh tóc, kính, tai và chữ trong nền.

## Nguồn

- https://pixel-monkey.com/posts/how-masking-in-lightroom-finally-let-me-stop-editing-the-whole-damn-frame/
- https://lecontephotographicsociety.org/training/editing/lightroom-classic/script/lc-lesson-17-masking-select-subject.html
- https://www.adobe.com/products/photoshop-lightroom/masking.html
- https://photo.tudiencau.com/editing/how-to-blur-the-background-of-a-photo
- https://frameandfocal.com/post-processing/how-get-buttery-smooth-backgrounds-lightroom-722214
- https://neurohive.io/en/ai-apps/ai-photo-enhancer-apps-review-improve-image-quality-online-for-free/
