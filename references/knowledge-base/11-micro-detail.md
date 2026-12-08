# 11. Nét vi mô (Micro-detail) — học thêm 07/12/2026 để lên 94+

## Vì sao cần

Skill đang 93/100, kém ảnh 2 (94) đúng 1 điểm ở tiêu chí Image Quality — chi tiết vi mô. Mọi tiêu chí khác đã bằng ảnh 2. File này gom 3 mảng kiến thức cần học để lấy lại điểm đó.

## 1. Nét vi mô là gì

- Sợi vải vest, sợi tóc, chữ nhỏ trên gáy sách, chữ/logo nhỏ trên băng rôn, chi tiết bằng khen — những thứ chỉ thấy rõ khi xem ảnh ở 100%.
- Khác với "nét" chung: nét chung là ảnh không mờ; nét vi mô là từng sợi, từng chữ đều đọc được.
- Kiểm tra: xem ở 100% — sợi vải, sợi tóc, chữ nhỏ có rõ hơn ảnh gốc không. Không rõ hơn = chưa đạt điểm 19.

## 2. Tách tần số (Frequency Separation) — từ file 03

- Tách ảnh thành 2 lớp: **Low** = màu + tông (không chi tiết), **High** = vân (lỗ chân lông, tóc, sợi vải, nếp nhăn nhỏ, không màu).
- Làm nét vân thì chỉ sửa lớp High, không động vào màu/tông — nên da không bị đổi màu, mặt không bị đổi.
- Cài đặt gốc (Photoshop, ảnh 24MP): blur lớp Low 4–8px (chân dung toàn thân) / 10–15px (cận mặt); High = Linear Light; làm việc trên lớp Low bằng lasso feather 5–15px; lớp High chỉ sửa nhẹ bằng Clone Stamp.
- High Pass sharpening 1–2px, chỉ trên mắt/môi/tóc — không sharpen da.
- Nhóm FS để opacity 70–85% cho thật; thêm Noise 1–3% Gaussian Monochromatic để da sửa khớp với hạt ảnh gốc.
- Da nhựa = blur cả 2 lớp chung (mất cả tông lẫn vân) hoặc blur lớp Low quá tay.

## 3. Upscale trung thực (Faithful Upscaling) — từ file 07

- Phân biệt: **faithful** (giữ đúng ảnh gốc, chỉ nét/lớn hơn) vs **creative** (bịa thêm chi tiết mới — đẹp nhưng không còn là ảnh thật).
- Dùng faithful cho ảnh người thật: Topaz Gigapixel Standard/High Fidelity V2, Lightroom Super Resolution (2×, không sinh thêm), Let's Enhance, Upscayl (miễn phí, Real-ESRGAN).
- Quy trình đúng: denoise/sharpen TRƯỚC khi upscale; upscale CUỐI CÙNG; bắt đầu 2× (an toàn), 4× cần ảnh gốc sạch; creativity = 0 / Resemblance cao nhất cho người thật.
- Không dùng creative (Magnific, Krea, Topaz Redefine/Bloom) cho ảnh chân dung thật — nó bịa mặt, chữ, logo.

## 4. Sharpening — từ file 06

- Lightroom Sharpening: Amount 30–60, Radius 0.8–1.2, Detail 15–35, Masking 30–80 (Masking cao để chỉ nét vùng chi tiết, không nét vùng mịn như da/trời).
- Giữ Alt khi kéo Masking để thấy vùng nào đang được sharpen.
- Không sharpen ảnh mờ nặng — sharpen chỉ làm "mờ mà sắc", không làm nét thật.

## 5. Áp vào skill (AI vẽ lại toàn bộ ảnh)

- Model AI không làm được tách tần số hay upscale thật — nó vẽ lại toàn bộ ảnh từ ảnh gốc + prompt.
- Cách duy nhất: mô tả rõ trong prompt từng loại vân cần nét (sợi vải, sợi tóc, chữ nhỏ, logo băng rôn), micro-contrast chỉ trên vùng có vân, không sharpen da, không bịa chi tiết.
- Skill đã áp dụng: mục MICRO-DETAIL trong prompt bước 1 và bước 2, cộng bước 3 riêng (tối đa 1 lần) chỉ làm nét vi mô khi bước 2 chưa đủ.
- Rủi ro: mỗi lượt AI thêm là một lần mặt có thể trôi — bước 3 chỉ chạy khi thật sự cần, và phải kiểm tra mặt lại sau bước 3.

## Nguồn

- `03-natural-skin-retouching.md` (frequency separation, DigitalWeddingPro — đã kiểm chứng live)
- `06-image-restoration.md` (sharpening, denoise)
- `07-image-upscaling.md` (faithful vs creative, Topaz/Lightroom/Let's Enhance/Upscayl)
- Báo cáo nghiên cứu đầy đủ: `~/workspace/research_notes/portrait-editing-knowledge-base-20261207-0229/report.md`
