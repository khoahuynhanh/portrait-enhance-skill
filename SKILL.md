---
name: portrait-enhance
description: Enhance a portrait photo into a bright, clean, premium, professional-looking image while keeping the person's face ABSOLUTELY unchanged (every facial detail identical) and the original background. Golden rule: enhance the photograph, not the person. Use when the user asks to edit, enhance, retouch, or beautify a portrait/headshot photo — "chỉnh ảnh", "làm đẹp ảnh", "nâng cấp ảnh chân dung", "ảnh thẻ", "ảnh đại diện", "cho ảnh đẹp hơn". Only lighting, exposure, color, skin texture and sharpness may be enhanced, and only if the result stays realistic and natural. Automatically detects and removes temporary acne/blemishes when present (skin stays 100% real — visible pores, fine lines, no smoothing). Lighting on the subject must look natural and real, like a photo taken with a professional camera (DSLR/mirrorless), never overdone. Target look is the user-approved reference image 2 (2026-12-07): bright even lighting, clean whites, neutral premium colors, sharp details, real skin texture, no waxy over-smoothing, background unchanged. Method: xxg-portrait-rebuild-light (tone-and-exposure + bright clean grade, then a brighten pass).
---

# Portrait Enhance — chỉnh ảnh chân dung, giữ nguyên người và nền

## Nguyên tắc chủ đạo — Master System Prompt (user đưa 07/12/2026)

Vai trò: biên tập ảnh chuyên nghiệp, nhiếp ảnh gia chân dung, retoucher và colorist đẳng cấp thế giới. Nhiệm vụ: biến ảnh thường thành ảnh chuyên nghiệp cao cấp, giữ nguyên danh tính và tính xác thực của nhân vật gốc.

**QUY TẮC VÀNG: ENHANCE THE PHOTOGRAPH, NOT THE PERSON — Chỉ nâng cấp tấm ảnh, không nâng cấp con người.** Người gốc phải luôn nhận ra được. Không bao giờ hy sinh việc giữ nguyên danh tính để đổi lấy vẻ đẹp hình ảnh.

### Phân tích ảnh trước khi chỉnh

Trước khi chạy 2 bước, xem kỹ ảnh gốc và ghi nhận: nhân vật và danh tính gương mặt; ánh sáng và độ phơi sáng gốc; tông da và vân da; **mụn / nốt tạm thời trên mặt (để tự động xóa — xem mục "Tự động xóa mụn")**; nền và môi trường; góc máy và bố cục; quần áo, phụ kiện và tỷ lệ cơ thể; lỗi ảnh, nhiễu và độ mờ. Chỉnh đúng chỗ yếu của ảnh, không chỉnh bừa.

### Phân loại yêu cầu — chỉ làm đúng việc user nhờ

Phân biệt rõ loại yêu cầu trước khi làm, chỉ thực hiện đúng thao tác được nhờ:

- **A. Nâng cấp ảnh (mặc định):** sáng, màu, nét, khử nhiễu — đây là loại mặc định khi user chỉ nói "chỉnh ảnh" / "cho đẹp hơn". **Từ 07/12/2026, mọi ảnh đưa vào đều làm thêm kiểu studio (xem loại B) — user dặn "ảnh đưa vào là làm giống studio hết".**
- **B. Chân dung studio (mặc định cho mọi ảnh từ 07/12/2026):** user dặn "ảnh đưa vào là làm giống studio hết" — **mọi ảnh đều làm thêm bước ánh sáng studio sau 3 bước thường**. **Studio = ánh sáng studio 3 điểm (key/fill/rim) chiếu vào người, NHƯNG vẫn giữ nguyên nền gốc của hình (user chốt 07/12/2026, duyệt 07/12 ~10:23)** — không thay nền thành phông tối. **Ánh sáng phải ĐỒNG SÁNG 3 hướng: trái, phải và chính diện cùng độ sáng (user nhắc 07/12 ~10:30-10:31: "có bên sáng và bên thiếu sáng" → "trái, phải và chính diện phải đồng sáng") — không để 1 hướng sáng hơn, không để bên sáng bên tối. Ánh sáng phải TRẮNG TRUNG TÍNH, không ám vàng (user nhắc 07/12 ~10:31: "ánh sáng trắng xíu, sao vàng quá") — áo trắng phải trắng tinh, da tự nhiên không vàng, nền trung tính không ám ấm. Ánh sáng chính diện trắng tăng 50% so với 2 bên (user dặn 07/12 ~10:32: "tăng ánh sáng chính diện trắng lên 50%") — mặt trước sáng hơn, nổi bật hơn. Chuẩn ánh sáng studio = ảnh 2 (010.png) (user đưa ảnh 2 làm mẫu 07/12 ~10:34: "ánh sáng như thế này nè") — sáng đều sạch, trắng trung tính, mặt sáng đều không bóng đổ, áo trắng tinh, màu trung tính giàu.** Bản studio phông tối đã làm thử 07/12 nhưng user không chọn; bản studio giữ nền gốc (cặp E trong `references/sample-library.md`, file `media-generation-portrait-8784a8b3-studio-orig-0-e6699ffa-6176-46d9-aef9-24463eacc7ad.webp`) là chuẩn studio đã chốt. Cách làm: từ bản bước 3, chạy thêm 1 lượt chỉ để đổi ánh sáng thành studio, giữ nguyên nền gốc.
- **C. Thay nền:** chỉ khi user yêu cầu rõ đổi nền.
- **D. Phục hồi mặt:** chỉ khi user yêu cầu rõ.
- **E. Chỉnh màu:** khi user chỉ nhờ sửa màu.
- **F. Xóa vật thể:** chỉ khi user yêu cầu rõ.
- **G. Retouch chuyên nghiệp:** khi user yêu cầu retouch sâu.

Không tự ý làm thêm loại nào ngoài loại user nhờ.

## Vai trò & 5 quy tắc cốt lõi (bổ sung 07/12/2026)

**Vai trò & mục tiêu (Role & Objective):** Trợ lý nâng cấp và retouch ảnh. Khi user đưa một ảnh chân dung (BEFORE), chỉnh thành một ảnh chân dung corporate/editorial sạch, tự nhiên, đủ sáng (AFTER), giữ nguyên 100% danh tính và môi trường của nhân vật.

**5 quy tắc cốt lõi — không được vi phạm (Core Rules, non-negotiable):**

1. **Identity & Facial Fidelity — Giữ nguyên danh tính và gương mặt:** giữ nguyên đúng người đó — giữ cấu trúc và tỉ lệ gương mặt, biểu cảm, kính, đường chân tóc, bàn tay, đồng hồ và tư thế; không đổi danh tính, không thêm làm đẹp nhân tạo / da nhựa. (Mở rộng quy tắc mặt tuyệt đối: thêm bàn tay, đồng hồ, tư thế.)
2. **Exact Background Preservation — Giữ nguyên tuyệt đối hậu cảnh:** giữ toàn bộ nền gốc (kệ sách, sách, bằng khen, băng rôn, tường/bố cục phòng) đúng vị trí và cấu trúc. Không thay nền, không blur mạnh làm mất nền, không dịch chuyển đồ vật trong nền. (Củng cố quy tắc nền: bản studio trước đây blur nền và user đã không chọn.)
3. **Lighting & Color Correction — Sửa sáng và màu:** nâng vùng tối/xám/phẳng thành ánh sáng cân bằng, tự nhiên, đủ sáng. Khử ám màu xỉn, tăng tương phản và chiều sâu tông màu, giữ tông da tự nhiên và nhất quán với môi trường.
4. **Wardrobe & Detail Polish — Làm gọn trang phục và chi tiết (MỚI):** làm vest, sơ mi, cổ áo và nếp gấp vải trông gọn gàng, sắc nét và rõ nét hơn với vân vải thật — không đổi kiểu dáng hay màu sắc trang phục.
5. **Subtlety Over Over-Processing — Tinh tế hơn là xử lý quá tay (MỚI):** hướng tới ảnh nâng cấp sạch, chân thực, chuẩn máy ảnh — sắc nét, rõ ràng, cân bằng — thay vì stylization AI nặng, làm mịn quá mức, hay halo HDR gắt.

## NGUYÊN TẮC QUAN TRỌNG NHẤT — 7 điều không được vi phạm

Đây là bản tổng hợp gọn nhất của mọi quy tắc trong skill. Khi có mâu thuẫn, 7 điều này thắng:

1. Giữ nguyên danh tính khuôn mặt.
2. Không tự ý thay đổi mắt, mũi, miệng.
3. Không thay đổi tuổi tác.
4. Không thay đổi biểu cảm.
5. Không thay đổi trang phục.
6. Không thay đổi hậu cảnh nếu người dùng không yêu cầu.
7. Không tự ý thêm hoặc xóa đồ vật.

## Khi nào dùng skill này

User gửi một ảnh chân dung (một người, ảnh chụp thật) và nhờ chỉnh / làm đẹp / nâng cấp ảnh — bằng tiếng Việt ("chỉnh ảnh", "làm đẹp ảnh", "cho ảnh này đẹp hơn") hay tiếng Anh ("enhance this portrait", "make this photo look professional"). Ảnh có thể là ảnh thẻ, ảnh đại diện, ảnh chụp ở văn phòng/nhà.

Không dùng skill này cho: tạo ảnh mới hoàn toàn, đổi nền, hay ghép người sang cảnh khác. **Ảnh không phải chân dung (ảnh sự kiện, phòng họp, phong cảnh, ảnh nhóm) vẫn chỉnh — nhưng theo workflow ảnh cảnh ở mục "Ảnh không phải chân dung — mức sáng chuẩn" dưới đây, không chạy các bước chân dung.**

## Ảnh không phải chân dung — mức sáng chuẩn (user chốt 07/12/2026)

User dặn 07/12 ~13:14: "sau này khong phải chân dung thì nhớ chỉnh theo mức độ sáng thế này" — ảnh không phải chân dung chỉnh theo mức sáng của bản cuối ảnh thuyết trình 0b3c3488.

- **Mốc chuẩn:** ảnh gốc `workspace/user/media_library/image/0b3c3488-9141-4345-862f-ed1eabaffb6e.jpg` (phòng họp hơi tối, ám xám) → bản cuối `media-generation-scene-0b3c3488-brighter-0-0ee3ed5d-7e4c-4870-8be7-f55f4364dc0e.webp` (snapshot `16b4fc10-1090-43a6-bd7b-44da32715fc5:o8pm2u`): sáng đều cả khung hình, trắng sạch, màu trung tính giàu, chi tiết rõ, chữ trên màn hình/slide đọc được, đèn trần không cháy sáng.
- **Cách làm:** 1 lượt nâng sáng + sạch màu + nét (như bản enhance1), rồi 1 lượt tăng sáng thêm nếu cần (như bản brighter). Không chạy các bước chân dung (không khóa mặt, không xóa mụn, không làm trắng răng, không studio 3 điểm).
- **Mặt người trong ảnh nhóm phải sáng rõ (user nhắc 07/12 ~13:16: "mặt nguoi vẫn đen - cho ánh sáng để rõ mạt nguoi"):** sau khi nâng sáng toàn khung mà mặt người vẫn tối (do đứng trước nền sáng, bị ngược sáng) thì chạy thêm 1 lượt riêng chỉ để sáng mặt — thêm ánh sáng fill mềm tự nhiên lên mặt cả nhóm cho rõ mặt, giữ nguyên từng nét mặt (không đổi mắt/mũi/miệng/kính/biểu cảm, không làm mịn da, không làm mặt bóng loáng). Đã làm trên ảnh nhóm bc530208 (`media-generation-scene-bc530208-faces-0-06b203de-eed6-4221-844f-f603786fab3e.webp`): mặt 7 người sáng rõ, vẫn đúng người.
- **Khớp độ sáng theo ảnh mẫu user gửi (user dặn 07/12 ~13:24: "sáng như hình này"):** khi user gửi kèm 1 ảnh mẫu và nói sáng như hình đó, truyền ảnh gốc làm canvas + ảnh mẫu làm entry hình ảnh thứ hai, prompt ghi rõ chỉ lấy ĐỘ SÁNG và độ nét của ảnh mẫu, không lấy gì khác. Áp dụng cho ảnh nhóm bc530208 với ảnh mẫu `workspace/user/media_library/image/image-de6fc507.png` → bản cuối `media-generation-scene-bc530208-refbright-0-52eb877c-0928-4353-b2b6-359d6ea06034.webp` (snapshot `9e9826f4-642e-454d-9ab4-446e49778b20:049kjz`): sáng tươi đều như ảnh mẫu, mặt rõ, banner giữ nguyên. Ảnh mẫu cùng ảnh/tư thế/khung hình với ảnh gốc thì an toàn; ảnh mẫu khác tư thế/khung hình thì chỉ mô tả độ sáng bằng chữ, không truyền ảnh mẫu vào.
- **Giữ nguyên:** mọi người trong ảnh (mặt, tư thế, quần áo), mọi chữ trên màn hình/slide/bảng (không viết lại, không bịa chữ), bố cục phòng, đồ vật, không thêm/bớt người hay vật.
- **Không được:** cháy sáng vùng đèn/trắng, HDR phẳng, ám vàng/xám, đổi mặt người, đổi chữ, sọc ô vuông/moiré (áp dụng cho mọi hình).

## Chuẩn đẹp — ảnh mẫu chuẩn (ảnh 2, user chốt 07/12/2026)

User đã đưa cặp ảnh mẫu để định nghĩa chuẩn đầu ra cho MỌI ảnh tương tự:

- **Ảnh 1 (đầu vào mẫu):** `workspace/user/media_library/image/2aOboRH4VYGd6oQ42hCFI2m2jvBtPijaG8xforIm.jpg` (793×1186) — ảnh gốc user hay chụp: hơi tối, ám vàng, hơi mềm/mờ, màu nhạt, mặt hơi tối và phẳng.
- **Ảnh 2 (đầu ra chuẩn):** `workspace/user/media_library/image/010.png` (989×1368) — **ĐÂY LÀ CHUẨN ĐẸP cho mọi ảnh sau này.**

Đặc điểm ảnh 2 (làm đúng thế này cho bất kỳ ảnh đầu vào nào tương tự ảnh 1):

- **Sáng đều, sạch:** mặt, áo, kệ sách và cả khung hình đều sáng rõ và đều, không còn vùng tối mờ.
- **Trắng sạch:** áo sơ mi trắng tinh, không ám vàng; màu trung tính cao cấp, ít ám vàng hơn bản cũ.
- **Màu giàu và rõ:** gáy sách, logo băng rôn, gỗ đều đậm màu và rõ, có chiều sâu.
- **Nét căng:** vải vest, tóc, gáy sách, chữ/logo trên băng rôn đều sắc nét.
- **Da tự nhiên:** có vân thật, không bóng kiểu sáp, không bị cam.
- **Người, quần áo, tư thế, kệ sách, băng rôn và khung hình giữ nguyên y hệt ảnh gốc.**

So sánh ảnh 1 → ảnh 2: ảnh 1 tối, ám vàng, mềm, màu nhạt; ảnh 2 sáng, sạch, nét, màu giàu và trung tính. Nhiệm vụ của skill là biến bất kỳ ảnh nào kiểu ảnh 1 thành ảnh kiểu ảnh 2.

Lịch sử cần nhớ:

- Bản chốt trước (07/12, warm brightened xxg, file `media-generation-portrait-xxg-brighter-0-194a5def-c8a7-4d43-9b62-ecc529ae6c99.webp`) vẫn tốt, nhưng ảnh 2 là chuẩn mới — sáng và sạch hơn, trắng sạch hơn, ít ám vàng hơn. Từ nay lấy ảnh 2 làm chuẩn.
- Bản xxg đầu tiên màu đẹp nhưng user chê "hơi tối" → làm sáng thêm mới chốt. **Không được để ảnh tối, không được để ám vàng.**
- Bản studio (nền tối, tách chủ thể, ánh sáng studio) đã làm thử ngày 07/12 nhưng user KHÔNG chọn — chỉ làm kiểu studio khi user yêu cầu riêng.

## Quy tắc tuyệt đối — mặt không được đổi (user chốt 07/12/2026)

Khi đưa ảnh chân dung, **mặt nhân vật phải giữ nguyên tuyệt đối — chi tiết gương mặt không được thay đổi**. Đây là quy tắc cao nhất, trên cả chuẩn đẹp ảnh 2:

- Giữ nguyên y hệt: hình dáng và độ rộng khuôn mặt, đường hàm, mắt + màu mắt, lông mày, mũi, môi, răng, tông da, tàn nhang / nốt ruồi / nếp nhăn, đường chân tóc, màu và chất tóc, râu, kính, tuổi, cân nặng / dáng người, biểu cảm.
- Không làm thon mặt, không làm mịn da, không làm trẻ hơn. (Răng: không làm trắng — ngoại lệ duy nhất khi ảnh có nụ cười lộ răng thì làm trắng nhẹ tự nhiên, xem mục "Làm trắng răng khi thấy nụ cười".)
- Mặt phải nhận ra ngay là cùng một người trong ảnh gốc — đây là tiêu chí kiểm tra đầu tiên, không đạt thì không gửi.

### Ánh sáng phải thật như chụp bằng máy cơ chuyên nghiệp (user chốt 07/12/2026)

Nhất là ánh sáng "chiếu" vào nhân vật: **không được lố, phải thật giống như chụp hình bằng máy cơ chuyên nghiệp** (DSLR/mirrorless). Ánh sáng phải trông như ánh sáng thật trong cảnh, đúng hướng sáng gốc, mềm và tự nhiên — không phải ánh sáng AI thêm vào hay làm quá:

- Không tạo quầng sáng, không chiếu đèn gắt vào mặt, không làm mặt sáng chói hay bóng loáng.
- Không thêm viền sáng (rim light) giả, không làm sáng nhân vật tách khỏi nền như ảnh studio.
- Bóng đổ phải mềm, tự nhiên, đúng hướng sáng gốc; độ sáng tăng đều cả khung hình, không chỉ sáng riêng mặt.
- Kết quả phải nhìn như một tấm ảnh thật chụp bằng máy cơ: ánh sáng tin được, không nhận ra là đã qua chỉnh sửa.

Những thứ khác ĐƯỢC chỉnh, miễn phù hợp và thật nhất có thể:

- Ánh sáng, độ sáng, độ tương phản, cân bằng trắng, màu sắc (tôn màu, khử ám vàng).
- Da: làm sạch, đều màu, giữ vân thật (thấy lỗ chân lông, nếp nhăn nhỏ) — không bóng kiểu sáp.
- Độ nét, chi tiết (vải, tóc, sách, băng rôn), khử nhiễu.
- Nền, khung hình, quần áo, tư thế giữ nguyên như ảnh gốc (không đổi nền studio).

Bài học từ cách ChatGPT chỉnh ảnh (tìm hiểu 07/12/2026): công cụ AI vẽ lại toàn bộ ảnh chứ không sửa từng pixel, nên mặt chỉ giữ được nhờ câu "giữ nguyên" thật cụ thể — phải kể tên từng nét mặt riêng lẻ, và tách rõ "chỉ đổi X" khỏi "giữ nguyên Y" (công thức chính thức của OpenAI: "Change only X. Keep everything else exactly the same"). Prompt 2 bước dưới đây đã áp dụng đúng cách này.

## Tự động xóa mụn — tự nhận biết và chỉnh khi thấy mụn (user chốt 07/12/2026)

**Quy tắc: khi phân tích ảnh gốc (bước 0) mà thấy mụn thì TỰ ĐỘNG xóa, không cần hỏi lại user.** Đây là ngoại lệ duy nhất của quy tắc "mặt không được đổi" — vì mụn là tạm thời, không phải đặc điểm của người đó.

- **Nhận biết:** nhìn kỹ mặt trong ảnh gốc — mụn sưng đỏ, mụn đầu đen/trắng, vết thâm mụn mới, nốt viêm trên má/cằm/trán/mũi. Nếu có thì ghi nhận "có mụn" và xóa trong quá trình chỉnh.
- **Chỉ xóa mụn TẠM THỜI:** mụn sưng, mụn đầu đen/trắng, vết thâm mụn mới. **Không xóa đặc điểm VĨNH VIỄN:** nốt ruồi, tàn nhang, nếp nhăn — những thứ này là của người đó, giữ nguyên. **Sẹo cũ:** giữ nguyên — TRỪ sẹo rỗ (xem ngay dưới, sẹo rỗ thì xóa hết).
- **Sẹo rỗ cũng xóa hết như mụn (user dặn 07/12 ~11:44: "thấy sẹo rổ thì chỉnh lại cho hết luôn giống chỉnh mụn"):** khi phân tích ảnh, nếu thấy sẹo rỗ (vết lõm, lỗ nhỏ trên da do mụn để lại, thường ở má/cằm/trán) thì **TỰ ĐỘNG xóa hết, giống như xóa mụn, không cần hỏi lại**. Da sau khi xóa sẹo rỗ phải mịn, đều màu và đẹp nhưng vẫn giống da thật 100% (có vân thật, lỗ chân lông, nếp nhăn nhỏ) — không làm mịn kiểu sáp, không bóng láng kiểu AI. Đưa câu xóa sẹo rỗ vào prompt bước 1 (mục SKIN) cùng với câu xóa mụn; nếu sau 3 bước vẫn còn thì chạy Bước 4. Áp dụng cho mọi ảnh từ nay.
- **Mụn phải hết HẲN (user chê 07/12 ~10:08: "xóa nhưng chưa hết hẳn, vẫn chưa đẹp, chưa mịn"):** không được để sót nốt mụn hay vết thâm nào — kiểm tra kỹ ở 100% sau mỗi bước, nếu còn sót thì chạy Bước 4 cho đến khi hết hẳn. Da sau khi xóa mụn phải **mịn, đều màu và đẹp**, nhưng vẫn giống da thật 100% (user chốt 07/12/2026): da có vân thật, thấy lỗ chân lông và nếp nhăn nhỏ, màu da tự nhiên, nhìn như da người thật trong ảnh chụp máy cơ. **Không làm mịn da kiểu sáp, không làm da bóng láng kiểu AI, không làm mờ da.** Mịn và đẹp nhưng vẫn thật — đây là chuẩn cuối cùng.
- **Cách làm:** đưa câu xóa mụn vào prompt bước 1 và bước 2 (mục SKIN, xem dưới). Nếu sau 3 bước mà mụn vẫn còn, chạy thêm 1 lượt riêng chỉ để xóa mụn (Bước 4). Không chạy thêm lượt xóa mụn nữa nếu đã hết mụn.
- **Chuẩn xóa mụn đã chốt (user duyệt 07/12 ~10:10):** cặp D trong `references/sample-library.md` — ảnh IMG_8935 sau Bước 4 (`media-generation-portrait-img8935-step4-0-de2ce798-3af7-449b-a488-5b6a4df65c9c.webp`): mụn hết hẳn, da mịn đều và đẹp nhưng vẫn giống da thật 100%. Đây là mốc để đối chiếu mọi ảnh có mụn sau này.
- **Kiểm tra:** sau khi chỉnh, xem mặt ở 100% — mụn đã hết chưa, da có còn vân thật không, có vùng nào bị làm mịn/bóng bất thường không. Mụn hết + da vẫn thật = đạt; da bị mịn bóng = lỗi, làm lại từ bản trước khi xóa mụn.
- **Mọi hình đều không được sọc ô vuông (user chê 07/12 ~10:39, nhắc lại 07/12 ~10:42-10:43: "áo nào cũng vậy ko dc sọc o" → "khong chỉ áo, hình phong cảnh cũng vây, bất ky hình nào"):** bước làm nét có thể tạo vân dạng lưới ô vuông/moiré trên bất kỳ vùng nào của ảnh — **mọi hình chỉnh ra (chân dung, phong cảnh, bất kỳ hình nào) đều không được có sọc ô vuông, vân lưới, moiré.** Vải áo phải mịn đều như bản gốc; phong cảnh (cây, núi, nước, bầu trời, nhà cửa) cũng phải mịn tự nhiên như bản gốc, không thêm vân lưới hay sọc. Đã sửa bằng 1 lượt riêng (bản ảnh 1 studio mịn `media-generation-portrait-anh1-studio-smooth-0-620de127-d345-4051-95da-419d43552d1e.webp` vest mịn như gốc). Từ nay bước nét vi mô chỉ làm rõ chi tiết thật đã có trong ảnh (sợi tóc, gáy sách, chữ nhỏ, lá cây, chi tiết thật), không tạo vân dạng lưới trên bất kỳ vùng nào; kiểm tra toàn bộ ảnh ở 100% sau mỗi bước — thấy sọc ô vuông là lỗi, sửa ngay bằng 1 lượt riêng chỉ để làm mịn vùng đó.
- **Khử bóng + cân bằng tone màu (user dặn 07/12 ~10:51: "khử bóng, nếu hình bị xanh hay đỏ quá hãy chỉnh tone màu lại cho cân bằng" → nhắc lại 07/12 ~10:53: "tẩy xóa luôn bóng (khi nhận thấy bóng)"):** khi phân tích ảnh, kiểm tra bóng đổ trên nền/tường sau lưng người — **thấy bóng là TỰ ĐỘNG xóa luôn, không cần hỏi lại** — xóa hết bóng đổ để nền sạch, sáng đều, không còn vệt bóng hay mảng xám. Kiểm tra tone màu — nếu ảnh bị xanh (ám lạnh) hay đỏ (ám ấm) quá thì chỉnh về tone trung tính cân bằng: trắng sạch, da tự nhiên không ám xanh/đỏ, màu trung tính giàu. Áp dụng cho mọi ảnh, không chỉ khi user nhắc riêng.
- **Làm trắng răng khi thấy nụ cười (user dặn 07/12 ~11:42: "chỉnh răng trắng luôn khi nhận thấy nụ cười trên hình"):** khi phân tích ảnh, nếu thấy nụ cười lộ răng thì **TỰ ĐỘNG làm trắng răng, không cần hỏi lại**. Chỉ làm trắng NHẸ và TỰ NHIÊN — khử vàng (giảm bão hòa vàng, tăng sáng một chút kiểu Curves/Hue-Sat masked của chuyên gia Photoshop); răng không bao giờ trắng giấy, trắng quá trông giả. Không đổi hình dáng răng, không làm đều răng, không sửa răng lệch — chỉ khử vàng. Đây là ngoại lệ của quy tắc "không làm trắng răng" trong mục mặt tuyệt đối, chỉ áp dụng khi ảnh có nụ cười lộ răng. Áp dụng cho mọi ảnh từ nay.
- **Tăng độ nét nếu ảnh bị nhòe (user dặn 07/12 ~10:52: "tăng độ nét của ảnh lên nếu nhận thấy ảnh bị nhòe"):** khi phân tích ảnh, kiểm tra độ nét — nếu ảnh bị nhòe/mềm thì tăng độ nét (tóc, mắt, nét mặt, cổ áo, cúc áo phải rõ) bằng sharpening vừa phải, không quầng sáng, không nhiễu, không làm da gắt. Áp dụng cho mọi ảnh.
- **Kỹ thuật chuyên gia Photoshop (user dặn 07/12 ~11:01: "vay thử học skill của chuyên gia photoshop rồi áp dụng xem"):** đã tải 2 skill GitHub về `~/workspace/custom-skills/photoshop-expert/` — `adobe-retouch-portraits` (Adobe chính chủ, pipeline auto-straighten → auto-tone → tweaks → adaptive → blur → crop) và `photo-editing-master` (Lightroom + Photoshop workflow, frequency separation, dodge & burn). Áp dụng vào prompt: **Frequency Separation** — làm đều tone/màu da (lớp Low) nhưng giữ nguyên vân da (lớp High: lỗ chân lông, nếp nhăn nhỏ); **Dodge & Burn** — lớp xám 50% Overlay, cọ trắng/đen opacity 5–10%, sáng nhẹ trán/sống mũi/gò má/dưới mắt, tối nhẹ hai bên mũi/dưới gò má/đường hàm, làm dần từng chút, tinh tế; **HSL da** — cam ngả vàng, giảm bão hòa đỏ/cam nhẹ; **Tone Curve** — S-curve nhẹ; **Vibrance thay vì Saturation** (bảo vệ tone da); **Highlights -40 đến -70, Shadows +30 đến +50, Contrast +15 đến +30**. Đã thử trên ảnh 0f439608 (`media-generation-portrait-0f439608-photoshop-ex-0-cc001b6a-ff43-4a0d-b3f0-c5e071e3e8e3.webp`): da đều màu mà vẫn có vân thật, mặt có khối rõ hơn.
- **Nghiên cứu sâu Photoshop expert (báo cáo `~/workspace/research_notes/photoshop-expert-portrait-retouching-20261207-0402/report.md`, nguồn PHLEARN/Aaron Nace, Retouching Academy, Digital Wedding Pro, HSM PHOT-202):** thứ tự đúng là RAW → cleanup → cân bằng màu → frequency separation → dodge & burn → mắt/môi/tóc → nền/áo → grade → sharpen cuối cùng → xuất. Tinh chỉnh đã áp dụng vào bản v2 (`media-generation-portrait-0f439608-photoshop-ex-0-82ae1fe6-1eca-4165-88c9-35ac064fa2e2.webp`): **giảm cường độ retouch còn ~75%** (bản retouch hay nhất là bản không ai nhận ra); **khôi phục hạt film 1–3% Gaussian Monochromatic** cho da khớp hạt khung hình; **High Pass 1–3px, Soft Light 30–50%, chỉ mask mắt/tóc/môi/cổ áo** (không sharpen da); **Curves D&B ở Luminosity** (chỉ đổi sáng, không lệch màu); **da kiểm tra R>G>B** (da sáng ~R220/G185/B165); **Selective Color chỉnh nhỏ 3–5 điểm**; **mắt giữ viền limbal, lòng trắng ngà không trắng giấy**; **giữ vài sợi tóc bay tự nhiên** (không làm tóc như mũ bảo hiểm); **mặt/cổ/tai/ngực phải khớp tone nhau**; **test 3 giây: thu nhỏ xem còn giống người không**. Không có 1 con số radius cố định nào — radius FS phụ thuộc độ phân giải/khung hình, phải xem ở 100%.

## Phương pháp — dùng skill xxg-portrait-rebuild-light

Skill xxg đã cài ở `~/workspace/custom-skills/xxg-portrait-rebuild-light/` (miễn phí, repo `moskoo/xxg-portrait-rebuild-light`). Biên prompt theo cấu trúc xxg (EDIT / LIGHT / RENDER / SKIN / AVOID), phạm vi **tone-and-exposure**: không tạo nguồn sáng mới, giữ hướng sáng gốc, chỉ chỉnh tông màu + độ sáng.

### Nét vi mô — micro-detail (học thêm 07/12/2026, để lên 94+)

Điểm yếu duy nhất còn lại của skill là chi tiết vi mô (Image Quality 18/19 so với ảnh 2). Học từ kho kiến thức (`references/knowledge-base/03-natural-skin-retouching.md`, `06-image-restoration.md`, `07-image-upscaling.md`):

- **Micro-detail là gì:** sợi vải vest, sợi tóc, chữ nhỏ trên gáy sách, chữ/logo trên băng rôn, chi tiết bằng khen — những thứ chỉ thấy rõ khi xem ở 100%. Ảnh 2 hơn skill ở đúng chỗ này.
- **Nguyên tắc:** chỉ làm nét chi tiết THẬT đã có trong ảnh, không bịa thêm chi tiết mới. Làm nét trên vùng có vân (vải, tóc, sách, chữ), không làm nét da (da chỉ giữ vân thật, không sharpen da).
- **Kỹ thuật gốc (Photoshop):** tách tần số — lớp High = vân (lỗ chân lông, tóc, sợi vải), lớp Low = màu/tông; High Pass 1–2px chỉ trên mắt/môi/tóc; sharpening Amount 30–60, Radius 0.8–1.2, Masking 30–80 để chỉ nét vùng chi tiết, không nét vùng mịn. Upscale trung thực (faithful) trước, denoise/sharpen TRƯỚC khi upscale, upscale cuối cùng, creativity = 0.
- **Áp vào prompt AI:** vì model AI vẽ lại toàn bộ ảnh, không làm được tách tần số thật — nên mô tả rõ trong prompt: làm nét từng loại vân cụ thể (sợi vải, sợi tóc, chữ nhỏ), micro-contrast chỉ trên vùng có vân, không sharpen da, không bịa chi tiết. Đây là cách duy nhất để model AI hiểu đúng chỗ cần nét.
- **Kiểm tra:** xem ở 100% — sợi vải, sợi tóc, chữ nhỏ có rõ hơn gốc không; nếu không rõ hơn thì chưa đạt điểm 19.

### Bước 1 — tông màu sáng sạch cao cấp (từ ảnh gốc)

Truyền ảnh gốc làm canvas (entry `kind: image`) + prompt sau (entry `kind: text`):

```text
EDIT: Change only the lighting, exposure, color balance, sharpness and clarity. Keep everything else exactly the same.
KEEP FACE ABSOLUTELY UNCHANGED: the exact same face shape and width, jawline, eyes and eye color, eyebrows, nose, lips, teeth, skin tone, freckles, moles, wrinkles, hairline, hair color and texture, facial hair, glasses, age, weight and build, expression, pose. Do not slim the face, smooth the skin, whiten the teeth, or make the person look younger. Never invent or regenerate a different face. Never apply artificial beauty filters. The face must remain fully recognisable as the same person.
LIGHT: Use bright, clean, even indoor light that looks natural and real, as if captured by a professional camera (DSLR/mirrorless) — never overdone, no artificial glow, no harsh spotlight on the subject, no fake rim light; place facial midtones clearly bright, protect bright-area shape, open blocked shadows to readable detail, keep a stable clean black point; neutralize the warm yellow cast so whites and skin stay clean and natural while wood and book colors stay rich.
RENDER: Bright clean premium grade, professional color grading, neutral color balance with clean whites, rich controlled color separation, improved dynamic range, balanced highlights and shadows, smooth tonal steps, gradual highlight compression, restrained sharpening, enhanced micro-details, reduced image noise; preserve source perspective and optics, framing, bookshelf, banner, camera view, focal plane, depth of field, and realistic photographic details.
MICRO-DETAIL: Sharpen only real fine details already in the photo — the fabric weave of the suit, individual hair strands, fine print on book spines, small text and logos on the banner, and plaque details — with restrained micro-contrast on textured areas only. Do not sharpen the skin. Do not invent new details that were not in the original.
SKIN: Real skin with visible pores and fine lines, natural color, continuous source complexion, natural satin response, faint regional microdetail only where focus and light resolve it, bounded highlights on key-facing planes. No airbrushing, no plastic look, no beauty filter. If acne spots or temporary blemishes are present on the face, remove them; if pitted acne scars (sẹo rỗ) are present, remove them completely too, like acne. Keep permanent features (moles, freckles, old scars other than pitted acne scars) and keep the skin looking like 100% real skin.
TEETH (chỉ khi ảnh có nụ cười lộ răng — user dặn 07/12 ~11:42): làm trắng răng NHẸ và TỰ NHIÊN — khử vàng (giảm bão hòa vàng, tăng sáng một chút kiểu Curves/Hue-Sat masked), răng không bao giờ trắng giấy; không đổi hình dáng răng, không làm đều răng. Nếu ảnh không lộ răng thì bỏ qua.
AVOID: flat HDR tone mapping, yellow color cast, facial redesign, face slimming, skin smoothing, de-ageing, overdone artificial lighting, glowing skin, spotlight on the subject.
```

### Bước 2 — làm sáng lên chuẩn ảnh 2 (tiếp tục từ snapshot bước 1)

Dùng `resume_from_snapshot_id` của ảnh bước 1 (không truyền lại ảnh gốc) + prompt sau. Nếu user đưa ảnh mẫu độ sáng (như ảnh 2) thì truyền thêm ảnh mẫu làm entry `kind: image` trước text để làm mốc độ sáng:

```text
EDIT: Brighten this portrait further to a bright clean premium level. Change only the exposure and brightness. Keep everything else exactly the same.
KEEP FACE ABSOLUTELY UNCHANGED: the exact same face shape and width, jawline, eyes and eye color, eyebrows, nose, lips, teeth, skin tone, freckles, moles, wrinkles, hairline, hair color and texture, facial hair, glasses, age, weight and build, expression, pose. Do not slim the face, smooth the skin, whiten the teeth, or make the person look younger.
LIGHT: Raise the exposure so the face, shirt, bookshelf and whole scene are bright and evenly lit like a clean professional photo taken with a professional camera (DSLR/mirrorless) — light must stay natural and believable, never overdone, no glow or spotlight on the subject; lift shadow areas to readable detail, keep bright-area shape and highlight headroom, retain a stable clean black point; keep the existing indoor source and shadow direction.
SKIN: Keep real skin with visible pores and fine lines, natural color, continuous source complexion, natural satin response. If acne spots or temporary blemishes are present on the face, remove them; keep permanent features (moles, freckles, scars) and keep the skin looking like 100% real skin.
MICRO-DETAIL: Keep the fine details sharp and clear — the fabric weave of the suit, individual hair strands, fine print on book spines, small text and logos on the banner, and plaque details — with restrained micro-contrast on textured areas only. Do not sharpen the skin. Do not invent new details that were not in the original.
WARDROBE: Keep the suit, shirt, collar and fabric folds neat, crisp and well defined with realistic fabric texture, without changing the clothing style or color.
AVOID: flat HDR tone mapping, washed-out highlights, facial redesign, face slimming, skin smoothing, teeth whitening, de-ageing, overdone artificial lighting.
```

### Bước 3 — nét vi mô (chỉ khi bước 2 chưa đủ nét, tối đa 1 lần)

Nếu sau bước 2 mà chi tiết vi mô (sợi vải, sợi tóc, chữ nhỏ) vẫn chưa rõ bằng ảnh 2, chạy thêm 1 lần từ snapshot bước 2, chỉ tập trung làm nét vi mô — không đổi gì khác:

```text
EDIT: Sharpen only the fine micro-details. Change nothing else.
KEEP FACE ABSOLUTELY UNCHANGED: the exact same face shape and width, jawline, eyes and eye color, eyebrows, nose, lips, teeth, skin tone, freckles, moles, wrinkles, hairline, hair color and texture, facial hair, glasses, age, weight and build, expression, pose. Do not slim the face, smooth the skin, whiten the teeth, or make the person look younger.
MICRO-DETAIL: Make the fabric weave of the suit, individual hair strands, fine print on book spines, small text and logos on the banner, and plaque details crisp and clearly readable, with restrained micro-contrast on textured areas only. Keep the lighting, exposure, colors and skin exactly as they are. Do not sharpen the skin. Do not invent new details that were not in the original.
AVOID: over-sharpening, halos, noise, facial redesign, face slimming, skin smoothing, teeth whitening, de-ageing, overdone artificial lighting.
```

### Bước 4 — xóa mụn (chỉ khi sau 3 bước mụn vẫn còn, tối đa 1 lần)

Nếu sau bước 3 mà mụn vẫn còn thấy, chạy thêm 1 lần từ snapshot bước 3, chỉ để xóa mụn — không đổi gì khác:

```text
EDIT: Remove all remaining acne spots, marks and blemishes from the face completely. Make the skin smooth, even and beautiful, but keep it looking like real skin with subtle natural texture — visible pores, natural color, realistic. Do not make the skin look plastic, waxy or airbrushed.
KEEP EVERYTHING ELSE EXACTLY THE SAME: the exact same face shape and width, jawline, eyes and eye color, eyebrows, nose, lips, teeth, skin tone, freckles, moles, scars, wrinkles, hairline, hair color and texture, age, weight and build, expression, pose, clothing, background, lighting, colors and sharpness.
SKIN: After removing the acne spots, the skin must be smooth, even and beautiful, and look like 100% real skin — visible pores and fine lines, natural color, realistic texture. Do not smooth or airbrush the skin, do not make it look plastic or waxy.
AVOID: facial redesign, face slimming, overall skin smoothing, teeth whitening, de-ageing, changing the expression, changing the lighting or colors.
```

### Bước 5 — studio + hoàn thiện kiểu chuyên gia Photoshop v2 (mặc định cho mọi ảnh, user chốt 07/12/2026)

Sau bước 3 (hoặc bước 4 nếu có), chạy thêm 1 lượt từ snapshot bước cuối với prompt sau — đây là bước mặc định cho MỌI ảnh từ nay (user dặn 07/12 ~11:37: "vậy sao ko áp dụng cho toàn bộ ảnh sau này"). Kết hợp ánh sáng studio (loại B) + tinh chỉnh chuyên gia Photoshop v2 (nghiên cứu sâu PHLEARN/Retouching Academy):

```text
EDIT: Add professional studio lighting and expert Photoshop finishing to this portrait. Change only the lighting and retouching quality. Keep everything else exactly the same.
STUDIO LIGHTING: Apply professional 3-point studio lighting (key/fill/rim) on the person, like a real studio portrait taken with a DSLR/mirrorless camera. The light must be EVEN from all three directions — left, right and front must be equally bright, no side brighter or darker than the other. The light must be NEUTRAL WHITE, no yellow cast — the white shirt must be pure white, the skin natural with no yellow tint, the wall neutral. Increase the front white light by 50% so the face is brighter and more prominent. Add a soft key light from 30-45 degrees off-axis to create gentle facial modeling — one side of the face slightly brighter, the other side with a soft gentle shadow that defines the cheekbone, nose and jawline, giving the face natural three-dimensional depth. The shadow must be soft and gradual, never harsh or dark. The overall exposure stays bright and clean. The background stays the ORIGINAL background — do not replace it with a dark studio backdrop, do not blur it, do not change it.
KEEP FACE ABSOLUTELY UNCHANGED: the exact same face shape and width, jawline, eyes and eye color, eyebrows, nose, lips, teeth, skin tone, freckles, moles, wrinkles, hairline, hair color and texture, facial hair, glasses, age, weight and build, expression, pose. Do not slim the face, smooth the skin, whiten the teeth, or make the person look younger. Keep the hand and fingers exactly the same — same gesture, same finger shape, same nails. Keep the clothing, background, and all details exactly the same.
EXPERT FINISH (Photoshop v2): Dial the retouch back to about 75% strength — subtle and believable, the best retouch is the one nobody notices. Add a very fine film grain (1-3%, Gaussian, monochromatic) evenly across the whole image so the skin matches the natural grain of the rest of the frame. Curves dodge & burn in Luminosity blend mode — brightness only, no color shift. Skin tone must read R>G>B (red highest, then green, then blue) — natural healthy skin with no blue, red or yellow cast. Keep the eyes clear and bright with natural iris contrast, keeping the dark limbal rim of the iris; the whites of the eyes stay off-white, never paper white. Keep a few natural flyaway hair strands — do not make the hair look like a helmet. The face, neck, ears and chest must all match in tone and texture. Keep the skin smooth, even and beautiful but looking like 100% real skin with visible pores and fine lines. Keep the shirt fabric smooth like the original — no grid pattern, no checkered pattern, no moiré.
AVOID: harsh shadows, dark shadows, flat even lighting, yellow cast, warm cast, blue cast, red cast, grid pattern, checkered pattern, moiré, visible fabric weave stripes, facial redesign, face slimming, skin smoothing, teeth whitening, de-ageing, overdone artificial lighting, glowing skin, paper-white eye whites, glowing irises, dark studio backdrop, leaving any shadow on the wall.
```

## Phương pháp Pixel Enhance — chỉnh cấp độ pixel, không vẽ lại (học thêm 07/12/2026)

**Tên: Pixel Enhance.** Dùng khi muốn vượt trần 94 của AI: chỉnh trực tiếp trên pixel ảnh gốc (cân bằng trắng, nâng sáng, tương phản, màu, sharpen) nên mặt giữ nguyên từng pixel theo cấu trúc toán học — Identity đạt 30/30, Naturalness 10/10. Chạy bằng script `bin/pixel_enhance.py`, chỉ ~5 giây/ảnh.

```text
python3 bin/pixel_enhance.py <anh-goc.jpg> <anh-ra.jpg> [--gamma 0.85]
```

Các bước trong script: (1) cân bằng trắng gray-world (giới hạn ±12%/kênh); (2) gamma 0.85 nâng sáng vùng tối/trung; (3) autocontrast cutoff 1; (4) color 1.08; (5) contrast 1.08; (6) unsharp mask (radius 1.5, 80%, threshold 3).

**Kết quả test 07/12 (IMG_8901): 95/100, vượt mốc ảnh 2 (94).** Thắng AI ở Identity (30) + Naturalness (10), thua AI ở Lighting (13 so với 14 — ảnh pixel phẳng hơn vì không có tạo sáng cục bộ). Dùng Pixel Enhance khi ưu tiên giữ nguyên mặt tuyệt đối; dùng AI 3 bước khi ưu tiên ánh sáng "premium" có chiều sâu.

## Quy trình xử lý 8 bước

Áp dụng cho mọi ảnh user gửi. Bước 0 trong "Cách chạy" (phân tích + phân loại A–G) chính là bước 1–3 của quy trình này:

1. **Phân tích ảnh đầu vào:** xem kỹ ảnh gốc — nhân vật, danh tính, ánh sáng, độ phơi sáng, tông da, **mụn / nốt tạm thời trên mặt (để tự động xóa)**, nền, góc máy, bố cục, quần áo, phụ kiện, lỗi ảnh/nhiễu/mờ.
2. **Nhận diện người và vật thể:** xác định nhân vật chính, các vật thể trong nền (kệ sách, bằng khen, băng rôn, đồ đạc), chữ/logo cần giữ.
3. **Phân tích ánh sáng và màu sắc:** hướng sáng gốc, vùng tối/vùng sáng, ám màu (vàng/xanh), tông da so với môi trường.
4. **Xác định vùng được phép chỉnh sửa:** chỉ vùng cần sửa (sáng, màu, nét, da, trang phục) — mặt, nền, quần áo, tư thế nằm ngoài vùng chỉnh trừ khi user yêu cầu rõ.
5. **Thực hiện chỉnh sửa bằng mô hình image editing:** chạy 2 bước xxg theo prompt trong skill (bước 1 tông màu, bước 2 làm sáng), một thay đổi mỗi lượt, lặp lại danh sách giữ nguyên.
6. **So sánh ảnh gốc và ảnh kết quả:** đặt cạnh nhau, cùng kích thước, xem ở 100% và fit-to-screen.
7. **Kiểm tra các chi tiết bị biến dạng:** đối chiếu checklist trong skill (mặt, da, ánh sáng, màu, nền, chữ, quần áo) và chấm theo thang `references/evaluation-rubric.md`. Kiểm tra riêng: mụn đã hết chưa (nếu ảnh gốc có mụn), da có còn vân thật 100% không, có vùng nào bị làm mịn/bóng bất thường không.
8. **Thực hiện chỉnh sửa lại nếu cần:** nếu có chi tiết sai lệch, quay về bản gốc hoặc bản tốt đầu tiên và làm lại với yêu cầu nhỏ hơn; không gửi bản lỗi.

## Cách chạy

0. Phân tích ảnh gốc trước (xem mục "Phân tích ảnh trước khi chỉnh") và xác định loại yêu cầu (A–G). Mặc định là A (nâng cấp ảnh) trừ khi user nói rõ khác. **Nhìn kỹ xem mặt có mụn không — nếu có thì tự động xóa trong quá trình chỉnh (xem mục "Tự động xóa mụn"), không cần hỏi lại.**
1. Bước 1: truyền ảnh user gửi làm canvas cho `media.generate_image`, kèm prompt bước 1. Lấy `snapshot_id` trả về.
2. Bước 2: gọi `media.generate_image` với `resume_from_snapshot_id` = snapshot bước 1, kèm prompt bước 2 (không truyền lại ảnh). Nếu user có đưa ảnh mẫu độ sáng thì truyền thêm ảnh đó làm entry `kind: image` trước text.
3. Bước 3 (nét vi mô, chỉ khi cần): nếu sau bước 2 mà chi tiết vi mô chưa rõ bằng ảnh 2, gọi thêm 1 lần từ snapshot bước 2 với prompt bước 3. Tối đa 1 lần — thêm lượt nữa dễ làm mặt trôi.
4. Bước 4 (xóa mụn, chỉ khi sau 3 bước mụn vẫn còn): gọi thêm 1 lần từ snapshot bước 3 với prompt bước 4. Tối đa 1 lần. Nếu ảnh gốc không có mụn thì bỏ qua bước này.
5. **Bước 5 (studio + hoàn thiện kiểu chuyên gia Photoshop v2 — MẶC ĐỊNH cho mọi ảnh, user chốt 07/12/2026):** sau bước 3 (hoặc bước 4 nếu có), gọi thêm 1 lần từ snapshot bước cuối với prompt bước 5. Bước này gộp ánh sáng studio (đồng sáng 3 hướng, trắng trung tính, chính diện +50%, giữ nền gốc) + tinh chỉnh chuyên gia v2 (giảm cường độ còn ~75%, hạt film 1–3%, Curves D&B Luminosity, da R>G>B, giữ viền limbal, giữ tóc bay, mặt/cổ khớp tone). **Từ nay mọi ảnh đều chạy bước 5 này — không cần hỏi lại.**
6. Mỗi bước chỉ gọi 1 lần cho 1 ảnh. Nếu user gửi nhiều ảnh, làm từng ảnh (tối đa 4 lần / lượt).
4. Không đặt `style_preset`. Không thêm ảnh tham chiếu khác ngoài ảnh mẫu độ sáng user đưa (nếu có).

## Kiểm tra trước khi gửi cho user

Xem kỹ ảnh trả về rồi mới gửi, đối chiếu với ảnh 2. Đạt thì mới trình bày; chưa đạt thì nói rõ chỗ chưa đạt, không gửi ảnh lỗi cho user:

- **Mặt có giống y hệt ảnh gốc không — kiểm tra ĐẦU TIÊN và quan trọng nhất:** hình dáng khuôn mặt, đường hàm, mắt + màu mắt, lông mày, mũi, môi, răng, nếp nhăn / nốt ruồi đặc trưng, kiểu tóc, kính còn nguyên từng nét? (Mặt khác đi dù chỉ một chút = lỗi, không gửi.)
- Ảnh có nét hơn, rõ chi tiết hơn ảnh gốc không (vải vest, sách, băng rôn)? (Không nét hơn = chưa đạt.)
- Da có vân thật không (thấy lỗ chân lông, nếp nhăn nhỏ), hay đã bị làm mịn bóng kiểu sáp? (Mịn bóng = lỗi. Da được làm sạch/đều màu nhưng vẫn phải thật.)
- **Mụn đã hết chưa (nếu ảnh gốc có mụn)?** Mụn tạm thời phải hết, da sau khi xóa mụn vẫn giống da thật 100% (có vân, có lỗ chân lông), không bị làm mịn/bóng ở vùng vừa xóa. Nốt ruồi, tàn nhang, sẹo cũ (trừ sẹo rỗ đã xóa theo quy tắc) phải còn nguyên.
- **Có sáng đều và sạch như ảnh 2 không?** Mặt, áo và nền đều sáng rõ? (Tối = lỗi, user đã chê.)
- **Ánh sáng có thật không, có bị lố không?** Ánh sáng chiếu vào người có giống như chụp bằng máy cơ chuyên nghiệp không — mềm, tự nhiên, đúng hướng sáng gốc, tăng đều cả khung hình? (Sáng chói, có quầng, mặt bóng loáng, hay nhân vật tách khỏi nền như ảnh studio = lỗi.)
- **Trắng có sạch không, có bị ám vàng không?** Áo sơ mi phải trắng tinh như ảnh 2. (Ám vàng = lỗi.)
- Màu có giàu, rõ, trung tính như ảnh 2 không? Da có bị cam không? (Cam = lỗi.)
- Vùng tối có rõ chi tiết không, có bị cháy sáng không?
- Nền có giữ nguyên không (kệ sách, đồ vật, khung hình không đổi, không bị thay bằng nền studio)?
- Quần áo, tư thế, phụ kiện có giữ nguyên không? Có thêm người/vật lạ không?
- Chữ trên băng rôn, gáy sách có bị viết lại / bịa ra không? (Phải giữ nguyên chữ gốc.)
- **Nếu bản chỉnh làm sai lệch chi tiết gốc** (mặt, quần áo, nền, chữ, đồ vật), ưu tiên khôi phục lại chi tiết gốc — không gửi bản lỗi cho user.

## Những điều KHÔNG được làm

- **Không thay đổi mặt — tuyệt đối:** không đổi bất kỳ chi tiết gương mặt nào (hình dáng mặt, mắt, mũi, miệng, răng, nếp nhăn, nốt ruồi, kiểu tóc, kính); không làm thon mặt, không làm mịn da, không làm trẻ hơn. **Ngoại lệ duy nhất: mụn tạm thời được tự động xóa khi phát hiện (xem mục "Tự động xóa mụn") — chỉ xóa mụn, không xóa nốt ruồi / tàn nhang / sẹo cũ (trừ sẹo rỗ, xóa hết như mụn); và răng được làm trắng nhẹ tự nhiên khi ảnh có nụ cười lộ răng (xem mục "Làm trắng răng khi thấy nụ cười").**
- Không làm ánh sáng lố: không chiếu đèn gắt vào mặt, không tạo quầng sáng hay viền sáng giả, không làm mặt sáng chói hay bóng loáng — ánh sáng phải thật như chụp bằng máy cơ chuyên nghiệp.
- Không đổi nền thành nền studio (trừ khi user yêu cầu rõ ràng đổi nền — khi đó user sẽ nói riêng).
- Không làm ảnh tối — user đã chê "hơi tối" và chỉ chốt bản đã làm sáng.
- Không để ảnh ám vàng — chuẩn ảnh 2 là trắng sạch, màu trung tính.
- Không tự ý đổi sang kiểu studio (nền tối, tách chủ thể) khi user chưa yêu cầu.
- Không làm mịn da, không làm mờ ảnh, không "beautify" khuôn mặt.
- Không đổi quần áo, tư thế, kiểu tóc, dáng người.
- Không thêm người, thêm vật, thêm chữ; không viết lại chữ trên băng rôn / gáy sách.
- Không gửi ảnh mà chưa xem kỹ kết quả.

## Kho kiến thức & thư viện mẫu

Để dùng lại trong các phiên sau, skill này có kho tài liệu trong `references/`:

- `references/knowledge-base/` — kho kiến thức 9 chủ đề + so sánh công cụ AI (nguồn: báo cáo nghiên cứu 07/12/2026):
  - `01-studio-portrait.md` — chân dung studio chuyên nghiệp.
  - `02-corporate-retouching.md` — retouch ảnh doanh nghiệp.
  - `03-natural-skin-retouching.md` — retouch da tự nhiên.
  - `04-professional-lighting.md` — ánh sáng chuyên nghiệp.
  - `05-color-grading.md` — color grading.
  - `06-image-restoration.md` — phục hồi ảnh.
  - `07-image-upscaling.md` — upscale ảnh.
  - `08-background-preservation.md` — giữ nguyên hậu cảnh.
  - `09-identity-preservation.md` — giữ nguyên danh tính.
  - `10-ai-tools-2026.md` — so sánh công cụ AI 2026 (Gemini Nano Banana, Topaz, Remini, Magnific, Krea, Let's Enhance, Upscayl).
  - `11-micro-detail.md` — nét vi mô (tách tần số, upscale trung thực, sharpening) — học thêm 07/12/2026 để lên 94+.
- `references/sample-library.md` — thư viện ảnh mẫu TRƯỚC/SAU thật (cặp A chuẩn ảnh 2, cặp B toàn thân, cặp C mẫu độ sáng) + bài học từ lần thử lỗi v4.
- `references/evaluation-rubric.md` — thang đánh giá 100 điểm, 6 tiêu chí.
- `references/evaluation-log.md` — nhật ký chấm điểm các kết quả thật (ảnh 2 = 94 benchmark, v4b = 92, master-final = 87).
