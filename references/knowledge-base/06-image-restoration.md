# 06 — Phục hồi ảnh cũ, mờ, nhiễu, hư hỏng (Image Restoration)

Phục hồi ảnh (restoration) là lấy lại thông tin vẫn còn trong ảnh; tái tạo (reconstruction) là vẽ nội dung mới khi thông tin đã mất. Hai việc khác nhau, kết quả khác nhau — và nhầm lẫn hai việc này là rủi ro lớn nhất về danh tính khi phục hồi ảnh chân dung.

> Lưu ý chung: các con số trong file này là điểm khởi đầu, không phải luật cứng — chúng thay đổi theo độ phân giải, loại file và chủ thể. Các con số chính xác từ Frame & Focal đã được đánh dấu là không kiểm chứng được nên không đưa vào file này.

## Nguyên tắc cốt lõi

- **Phục hồi (restoration) lấy lại được; tái tạo (reconstruction) vẽ lại.** Phục hồi làm việc với thông tin vẫn còn đó (bụi, xước, phai màu chỉ che thông tin đi); khi thông tin đã mất, người chỉnh chỉ có thể vẽ nội dung mới — đó là tái tạo, một công việc khác với kết quả khác.
- **Thứ tự quan trọng:** trung hòa ám màu → bụi/xước → rách → tông màu → tô màu cuối cùng (tô màu che đi lỗi tông màu, nên tô màu phải làm cuối).
- **Scan đúng cách là một nửa công việc:** mỗi pixel thật trên mặt là một pixel mà AI không phải bịa ra.
- **Khử nhiễu trước, sharpen sau.** Sharpen không làm ảnh mờ nặng trở nên nét — nó chỉ làm ảnh mờ trở nên "sắc nhưng vẫn sai".
- **Cảnh giác với lời hứa phục hồi hoàn hảo** từ một tấm ảnh mất nửa khuôn mặt — không công cụ nào làm được điều đó một cách trung thực.

## Quy trình chuẩn

### 1. Scan / chụp lại đúng cách

1. Scan ở độ phân giải cao: **slide 35 mm: 3.600–4.000 DPI; ảnh in nhỏ: ≥ 600 DPI** — "mỗi pixel thật trên mặt là một pixel mà AI không phải bịa ra".
2. Scan để giữ highlight (highlight đã clip thì không sửa được); không dán băng keo / ép plastic / dán keo trước khi scan.
3. Lưu file dạng **TIFF/PNG, không phải JPEG** (mỗi lần lưu JPEG là một lần mất chi tiết).

### 2. Trung hòa ám màu trước

- Ám màu do hóa chất cũ phai / scan sai (vàng, đỏ, magenta, ám cam của giấy) thường là lỗi dễ sửa nhất — làm bước này trước mọi bước khác.

### 3. Xóa bụi / xước — trên layer nhân bản, ở zoom 100%, trước khi làm tông màu

- Hư hỏng ẩn trong vùng tương phản thấp và sẽ lộ ra khi tăng contrast, nên phải xử lý trước bước tông màu.
- Vết nhỏ: Spot Healing / Clone Stamp. Vết xước dài: lấy mẫu vân/hạt xung quanh và dựng lại dọc theo đường xước.
- AI inpainting hiệu quả với vết xước nhỏ, mỏng trên nền đồng nhất.

### 4. Sửa rách / góc mất

- Vùng mất là nền trơn (tường/trời/nền studio) thì dựng lại từ mẫu xung quanh được.
- Vùng mất chứa người/vật thì đó là vẽ, không phải sửa — phải nói rõ với người nhận.

### 5. Tông màu (tone)

- Dựng lại độ sáng / tương phản / dải tông mà giấy đã mất — ảnh in cũ thường phẳng; khôi phục lại dải tông, không thêm contrast chỉ vì muốn thêm. Dùng Levels/Curves, không chỉ dùng thanh contrast toàn cục.

### 6. Khử nhiễu (denoise)

- Khử nhiễu bằng AI trước, rồi mới sharpen.
- **Lightroom AI Denoise: Amount ~50 (mặc định); 30–50 cho ISO 3200–6400, 50–70 cho ISO cao hơn**; sau đó giữ Luminance thủ công ở 0–10.
- Khử nhiễu thủ công: Color 25 (mặc định của RAW, khoảng 25–40), Luminance 10–30 (tăng từ từ ở zoom 100%), Detail ~50, Contrast 0–20.

### 7. Khử mờ / sharpen (deblur / sharpen)

- Mờ nhẹ do rung tay / lấy nét lệch có thể cải thiện bằng edge sharpening: **Lightroom Sharpening Amount 30–60, Radius 0,8–1,2, Detail 15–35, Masking 30–80** — Masking càng cao thì vùng mịn (da, trời) càng ít bị sharpen; giữ phím Alt khi kéo Masking để thấy vùng nào đang được sharpen.
- Mờ nặng không thể làm nét được — sharpen chỉ làm nó "sắc nhưng vẫn sai".

### 8. Tô màu (colourise) — chỉ sau khi tông màu đã sửa xong

- Chỉ tô màu khi tông màu đã đúng; tô màu trước sẽ che đi lỗi tông màu.

## Cái gì phục hồi được / một phần / không phục hồi được

| Thường phục hồi được (cao) | Phục hồi một phần | Không phục hồi được một cách trung thực |
|---|---|---|
| Bụi, đốm mốc, foxing (đốm nâu), xước nhẹ, vết bẩn | Rách lớn / góc mất (nền trơn: dễ; chứa người/vật: phải tái tạo) | Mặt mờ do chuyển động / mất nét — không công cụ nào cho ra gương mặt nhận diện được |
| Phai màu, ố vàng, xám phẳng / tương phản thấp (nếu còn chút dải tông) | Xước cắt qua mặt/tóc/quần áo; phai nặng (nhiễu/hạt tăng theo mỗi lần nâng sáng — dùng được, không sắc nét) | Lỗ chỗ nơi mắt/miệng từng ở đó — mọi cách lấp đều là ý tưởng của người phục hồi về khuôn mặt |
| Ám màu do hóa chất cũ / scan sai | Scan độ phân giải thấp / ảnh in nhỏ (upscale giúp xem dễ hơn, không tái tạo đáng tin cậy chi tiết gốc) | Hư hỏng do nước làm bong lớp nhũ (emulsion) — lớp đó đã mất hẳn về mặt vật lý |
| Rách nhỏ, góc mất (vùng trơn) | Mờ nhẹ / rung tay (cải thiện marginal) | Chi tiết chưa từng có trong khung hình (nhẫn, số nhà, mặt người ở nền); chữ viết tay đã phai hẳn (có thể làm đậm lên, không khôi phục được) |

## AI phục hồi — giúp được gì và thất bại ở đâu

- **AI giúp được:** phai màu/ố vàng, nhiễu hạt phim/nhiễu số, xước nhẹ/bụi, mờ nhẹ, độ phân giải thấp (chi tiết "trông hợp lý", không phải chi tiết được khôi phục).
- **AI thất bại / rủi ro:** mờ nặng ("AI không có đủ thông tin cạnh"), **mặt rộng 12 px ("không lấy lại được nét nhận diện")**, hư hỏng cắt qua mặt. "Mặt rộng 12 pixel không lấy lại được nét nhận diện" là nỗi thất vọng thường gặp nhất.
- "Hãy cảnh giác với bất kỳ ai hứa kết quả hoàn hảo từ một tấm ảnh mất nửa khuôn mặt."

## Lỗi thường gặp

- Tô màu trước khi sửa tông màu xong — màu che đi lỗi tông màu.
- Xóa bụi/xước sau bước tông màu — hư hỏng ẩn trong tương phản thấp sẽ lộ ra khi tăng contrast.
- Lưu file làm việc dạng JPEG (mỗi lần lưu mất thêm chi tiết) thay vì TIFF/PNG.
- Scan độ phân giải thấp rồi kỳ vọng upscale/AI tái tạo lại chi tiết gốc một cách trung thực.
- Sharpen ảnh mờ nặng với hy vọng nó trở nên nét — kết quả chỉ "sắc nhưng vẫn sai".
- Tin AI phục hồi mặt 12 px hoặc mặt mờ do chuyển động sẽ cho ra đúng người — AI chỉ bịa ra một gương mặt "trông hợp lý", không phải gương mặt thật.
- Lấp lỗ chỗ mắt/miệng mà không nói rõ đó là tái tạo, không phải phục hồi.

## Áp dụng cho skill portrait-enhance

- Skill portrait-enhance làm loại A mặc định (nâng cấp ảnh: sáng, màu, nét, khử nhiễu) — phục hồi mặt (loại D) chỉ làm khi user yêu cầu rõ; không tự ý "phục hồi" một khuôn mặt mờ/hỏng thành một gương mặt khác, vì đó là tái tạo, không phải phục hồi.
- Thứ tự của skill khớp với quy trình này: trung hòa ám màu trước, rồi mới làm sáng/tôn màu; khử nhiễu trước, sharpen sau, với Amount 30–60 / Radius 0,8–1,2 / Masking 30–80 để da và vùng mịn không bị sharpen quá tay.
- Khi ảnh gốc quá mờ/nhỏ (mặt chỉ vài chục pixel trở xuống), phải báo rõ giới hạn cho user thay vì để AI bịa ra nét mặt mới — giữ nguyên danh tính quan trọng hơn ảnh trông "nét".

## Nguồn

- https://clippingpathservice.com/blog/photo-restoration-what-can-and-cannot-be-recovered
- https://sepiafoto.com/en/guides/restore-old-photo
- https://pinin.ai/restore-old-slides/
- https://radbin.ai/blog/restore-old-photos-without-changing-the-face/
- https://z.tools/blog/ai-old-photo-restoration
- https://creativehut.org/library/adobe-lightroom-clarity-colour-and-export/
- http://grantanthony.co.uk/learn/sharpening-and-noise/
