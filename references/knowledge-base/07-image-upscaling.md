# 07 — Image Upscaling (Phóng to ảnh)

Phóng to ảnh có độ phân giải thấp mà vẫn giữ đúng nội dung gốc — phân biệt khi nào công cụ chỉ làm nét ảnh cũ và khi nào nó bịa thêm chi tiết mới.

## Nguyên tắc cốt lõi

- **Faithful upscaler** (Topaz Gigapixel Standard / High Fidelity, Let's Enhance, Upscayl, Lightroom Super Resolution) cố giữ ảnh đúng như cũ, chỉ làm nét hơn / lớn hơn. Dùng cho ảnh thật của người, sản phẩm, tài liệu — bất cứ thứ gì mà độ chính xác quan trọng.
- **Creative upscaler** (Magnific, Krea ở chế độ creative, Topaz Redefine / Bloom) dùng diffusion để hallucinate chi tiết mới: lỗ chân lông, vân vải, lá cây. Kết quả ấn tượng nhưng không còn là cùng một bức ảnh. Phù hợp với AI art; là vấn đề với khuôn mặt thật, sản phẩm hoặc ảnh ID.
- "Creative upscaling can change faces, logos and text. Never use it on ID photos, evidence, product labels or client portraits without checking every detail at 100 percent zoom."
- Upscaling **không khôi phục** thứ chưa từng được ghi lại; nó chỉ dự đoán chi tiết hợp lý. Ảnh gốc nhỏ / mờ có thể nhận thêm đặc điểm bịa ra.
- Các con số trong file này là điểm khởi đầu từ các tác giả được trích dẫn, không phải luật cố định — chúng thay đổi theo độ phân giải, loại file và chủ thể.

## Quy trình chuẩn

1. **Bắt đầu bằng faithful, ở 2× trước.** Dùng Lightroom Super Resolution hoặc Gigapixel Standard / High Fidelity ở 2×. Không làm một lượt 4× duy nhất trên khuôn mặt — một test ghi nhận 4× cho "waxy face, smeared texture and halos". (Chuỗi Bloom 2× rồi Gigapixel 2× từng thắng test cho AI art, nhưng chuỗi đó bịa chi tiết — không dùng cho ảnh người thật.)
2. **Denoise / sharpen TRƯỚC khi upscale; upscale là bước cuối trong chuỗi phục hồi.** Mẹo chuyên nghiệp: đừng đưa ảnh low-res nhiều nhiễu thẳng vào Gigapixel — làm sạch trước bằng Topaz Photo AI (Denoise / Sharpen), xuất TIFF sạch, rồi mới đưa vào Gigapixel.
3. **Đặt creativity = 0 cho người thật.** Topaz: face creativity 0; Krea: Resemblance ở mức cao (tối đa). Magnific: chỉ dùng Precision mode khi chủ thể phải giữ nguyên.
4. **Chọn model theo ảnh gốc (Topaz Gigapixel):**
   - Standard V2 — mặc định tốt nhất cho chân dung / sản phẩm sạch.
   - High Fidelity V2 — lựa chọn "purist" cho file chất lượng cao đã nét sẵn.
   - Low Resolution — ảnh lấy từ web / crop nặng.
   - Recovery — ảnh scan cũ mà hạt nhiễu đã biến thành khối JPEG.
   - Redefine — AI art / tài sản low-res thiếu texture; **có thể thay đổi mặt và chữ, dùng thận trọng**.
   - Face Recovery Gen 2: chế độ Realistic là mặc định — "attempts to recover the face exactly as it appears"; chế độ Creative thì bịa. Preserve Face toggle + thanh Sharpen / Denoise đều mặc định 50 (thang 0–100).
   - Tỉ lệ có sẵn: 1× / 2× / 4× / 6× / 8×.
5. **Lightroom Super Resolution — bước đầu tiên cho ảnh chụp bằng máy ảnh.** Photo > Enhance, gấp đôi chiều rộng / chiều cao (4× số pixel), dùng được cho RAW, **không generative, không tốn Adobe credit, không thay đổi thứ chưa từng có trong ảnh**.
6. **Kiểm tra ở 100%:** khuôn mặt, chữ, logo, trang sức, họa tiết lặp lại (vải, gạch, lá cây) — đó là những chỗ chi tiết bịa lộ ra đầu tiên.

## Công cụ tốt nhất 2026 (theo báo cáo)

- **Topaz Gigapixel — chuẩn desktop cho faithful work.** Chạy local bằng GPU, render local không giới hạn (gói subscription), có face recovery, các model Standard, High Fidelity V2, Low Res, Recovery, Text & Shapes, Art & CG, cộng thêm generative Redefine / Bloom. "The output looks like a sharper version of the original, not a reinterpretation." Trong Photoshop: Generative Upscale, model Topaz Gigapixel ~10 credits tới ~25 MP; Topaz Bloom có trần ~9 MP trong tích hợp đó.
- **Lightroom Super Resolution** — xem bước 5 ở trên.
- **Crystal (Replicate) — dẫn đầu cloud / API cho nguồn AI-generated.** Tới 10×, tới 200 MP (trần cao nhất được trích dẫn), ~$0.025 mỗi lần upscale qua Replicate API (giá chưa kiểm chứng, cần xem trang nhà cung cấp). Giữ ý đồ của generator mà không thêm nhiều.
- **Let's Enhance — tốt nhất online trong test độc lập (xem file 10).** In ấn / e-commerce, tới 256 MP, có API.
- **Upscayl — miễn phí, open-source, local.** Model Real-ESRGAN, tới 16× (mạng 4× + resize), xử lý batch theo thư mục, không watermark, ảnh không rời khỏi máy; cần GPU tương thích Vulkan.
- **Magnific (nay thuộc Freepik) — creative king.** Thanh Creativity là tính năng quyết định: ở mức cao nó bịa lỗ chân lông, vân vải, lá cây. "A poor fit for real photos where likeness must be preserved."
- **Krea Enhancer — công cụ trình duyệt đa engine.** 2× miễn phí không cần tài khoản, tới 8K+ ở gói trả phí, thanh Resemblance để bám sát bản gốc, có cả model Topaz.

## Giới hạn

- 2× an toàn cho hầu hết ảnh thật; 4× cần ảnh gốc sạch và model faithful; 6–8× chỉ cho in ấn / AI art, không cho chân dung cần giữ danh tính.
- Chữ / logo: ngay cả công cụ tốt nhất trong test Neurohive cũng bịa chữ số / từ. Không bao giờ tin chữ đã upscale nếu chưa đối chiếu với bản gốc.
- Khuôn mặt: model generative có thể trả về một khuôn mặt đẹp nhưng rõ ràng không phải người trong ảnh — "Magnific had not failed. I had used the wrong tool for fidelity work."

## Lỗi thường gặp

- Đưa ảnh nhiễu, low-res thẳng vào upscaler mà không denoise / sharpen trước.
- Một lượt 4× duy nhất trên mặt → mặt sáp, texture nhòe, halo.
- Dùng creative upscaler (Magnific, Redefine / Bloom, Krea creative) cho ảnh người thật rồi ngạc nhiên vì mặt đổi.
- Để creativity / Resemblance ở mặc định khi upscale chân dung.
- Tin chữ, logo, số sau khi upscale mà không kiểm tra lại với bản gốc.
- Upscale 6–8× cho chân dung cần giữ danh tính.

## Áp dụng cho skill portrait-enhance

- Skill chỉ dùng faithful upscaler cho ảnh chân dung thật; creative upscaler không bao giờ là bước mặc định.
- Thứ tự cố định: làm sạch (denoise / sharpen) trước, upscale faithful 2×, kiểm tra mặt ở 100% rồi mới tính bước tiếp theo.
- Nếu ảnh gốc quá nhỏ / mờ, chấp nhận giới hạn: upscale không tạo ra chi tiết chưa từng có, và không được để model bịa một khuôn mặt "hợp lý" thay cho mặt thật.

## Nguồn

- https://digitaltatva.com/best-ai-image-upscalers/
- https://www.rangy.ai/blog/best-ai-image-upscaler-2026/
- https://www.creativeainews.com/articles/best-ai-image-upscaler-topaz-photoshop-upscayl-2026/
- https://chasejarvis.com/blog/topaz-ai-image-upscaler/
- https://aidemos.com/tools/topaz-gigapixel-ai
- https://apatero.com/blog/best-ai-image-upscaler-2026-topaz-magnific-upscayl
- https://neurohive.io/en/ai-apps/ai-photo-enhancer-apps-review-improve-image-quality-online-for-free/
