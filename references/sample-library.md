# Thư viện ảnh mẫu — Portrait Enhance

Thư viện này ghi lại các cặp ảnh TRƯỚC / SAU thật từ công việc chỉnh ảnh của user (07/12/2026). Không có cặp nào bịa ra. Mỗi cặp gồm: ảnh gốc, ảnh sau chỉnh sửa, phân tích sự khác biệt, kỹ thuật đã dùng, và những chi tiết bắt buộc phải giữ nguyên.

Chuẩn đẹp chung cho mọi cặp: ảnh 2 (cặp A) — sáng đều sạch, trắng sạch không ám vàng, màu trung tính giàu, nét căng, da tự nhiên, ánh sáng thật như máy cơ.

---

## Cặp A — Chuẩn đẹp (nửa người, tay chắp) — USER CHỐT

**Ảnh gốc:**
`workspace/user/media_library/image/2aOboRH4VYGd6oQ42hCFI2m2jvBtPijaG8xforIm.jpg` (793×1186, 194.292 byte)

**Ảnh sau chỉnh sửa (chuẩn đẹp):**
`workspace/user/media_library/image/010.png` (989×1368, 1.827.938 byte)

**Phân tích sự khác biệt (gốc → sau):**
- Gốc: hơi tối, ám vàng, hơi mềm/mờ, màu nhạt, mặt hơi tối và phẳng, áo sơ mi trắng ngả xám/vàng.
- Sau: sáng đều và sạch cả khung hình; áo sơ mi trắng tinh, không ám vàng; màu trung tính cao cấp, ít ám vàng; gáy sách, logo băng rôn, gỗ đậm màu và rõ, có chiều sâu; vải vest, tóc, gáy sách, chữ/logo trên băng rôn sắc nét; da tự nhiên, có vân thật, không bóng kiểu sáp, không bị cam.
- Người, quần áo (vest đen, sơ mi trắng, đồng hồ), tư thế tay chắp, kệ sách, băng rôn JCCH và khung hình giữ nguyên y hệt.

**Kỹ thuật đã dùng:**
- Phương pháp xxg 2 bước (tone-and-exposure): bước 1 tông màu sáng sạch cao cấp + trung hòa ám vàng; bước 2 làm sáng lên chuẩn ảnh 2 (qua `resume_from_snapshot_id`).
- Công thức "Change only X. Keep everything else exactly the same" + kể tên từng nét mặt riêng lẻ để khóa mặt.

**Chi tiết bắt buộc phải giữ nguyên:**
- Mặt: hình dáng, mắt, mũi, miệng, răng, nếp nhăn, nốt ruồi, kiểu tóc, kính.
- Tư thế tay chắp, đồng hồ, vest, sơ mi.
- Kệ sách, băng rôn JCCH, chữ/logo trên băng rôn và gáy sách (không viết lại).
- Khung hình và bố cục.

---

## Cặp B — Toàn thân (tay khoanh) — kết quả tốt nhất

**Ảnh gốc:**
`workspace/user/media_library/image/b0a49991-8c56-4b2f-a506-bb222871ec54.jpg` (toàn thân, tay khoanh trước ngực, đứng trước kệ sách)

**Ảnh sau chỉnh sửa (tốt nhất):**
`/home/hatch/workspace/imagine_media/media-generation-portrait-fullbody-v4b-refined-0-29a8c835-ce51-41e3-9ee5-8393b9ce9597.webp` (779.508 byte)

**Phân tích sự khác biệt (gốc → sau):**
- Gốc: hơi tối, ám vàng nhẹ, màu nhạt, nửa dưới (quần, kệ dưới) tối và ít chi tiết, mặt hơi phẳng.
- Sau: sáng đều sạch; màu sách và gỗ đậm rõ hơn (đỏ, vàng, xanh lá nổi hơn); tương phản và chiều sâu tốt hơn — người nổi khỏi nền; vải vest, gáy sách, chữ băng rôn nét hơn; nửa dưới sáng hơn, đọc được chi tiết; áo sơ mi trắng sạch; ánh sáng mềm tự nhiên, đúng hướng sáng gốc, không quầng, không chói.
- Toàn thân, tay khoanh, vest, sơ mi, kệ sách, băng rôn, kệ xanh, bình nước và sàn nhà giữ nguyên.

**Kỹ thuật đã dùng:**
- Skill 2 bước (tông màu + làm sáng) rồi thêm một lượt tinh chỉnh chỉ bằng chữ (không truyền ảnh tham chiếu): tăng độ giàu màu, tương phản/chiều sâu, độ nét, sáng đều cả khung kể cả nửa dưới.
- Prompt tinh chỉnh ghi rõ "không đổi tư thế, không đổi khung hình, không crop" để khóa bố cục.

**Chi tiết bắt buộc phải giữ nguyên:**
- Mặt (tuyệt đối), tay khoanh, vest, sơ mi, toàn thân.
- Kệ sách, băng rôn, kệ xanh, bình nước, sàn nhà, khung hình toàn thân.

### Bài học từ lần thử lỗi (v4) — GHI NHỚ

**File lỗi:**
`/home/hatch/workspace/imagine_media/media-generation-portrait-fullbody-v4-refined-0-b12ee141-a00d-495a-9192-52ee46c6d667.webp`

**Chuyện gì xảy ra:** khi tinh chỉnh, ảnh 2 (nửa người, tay chắp) được truyền vào làm ảnh tham chiếu. Mô hình đã copy luôn bố cục và tư thế của ảnh 2: kết quả thành ảnh nửa người, tay chắp — sai tư thế (tay khoanh) và sai khung hình (toàn thân) của ảnh gốc. Bản này đã bị loại, không gửi cho user.

**Bài học (ghi vào skill):** KHÔNG BAO GIỜ truyền ảnh tham chiếu có tư thế/khung hình khác làm input hình ảnh. Muốn lấy chuẩn đẹp của ảnh mẫu thì chỉ mô tả bằng chữ (sáng đều, màu giàu, tương phản, nét) — không đưa ảnh mẫu vào. Ảnh tham chiếu chỉ được dùng khi user tự đưa ảnh mẫu độ sáng trong lượt đó, và phải ghi rõ trong prompt là chỉ lấy độ sáng, không lấy tư thế/khung hình.

---

## Cặp C — Ảnh mẫu độ sáng (nửa người) → toàn thân sáng theo mẫu

**Ảnh mẫu độ sáng (user đưa):**
`workspace/user/media_library/image/image-266775b5.png` (2.498.103 byte) — ảnh nửa người, tay chắp, đồng hồ, rất sáng, sạch, trắng tinh, màu trung tính, nét căng. Đây là mốc độ sáng user muốn.

**Ảnh gốc cần chỉnh:** toàn thân `b0a49991-8c56-4b2f-a506-bb222871ec54.jpg` (giống cặp B).

**Ảnh sau chỉnh sửa:**
`/home/hatch/workspace/imagine_media/media-generation-portrait-fullbody-bright-match-0-373055d8-6d40-4ccf-b448-8fd4b9487124.webp` (848.784 byte)

**Phân tích sự khác biệt (gốc → sau):**
- Gốc: tối hơn, ám vàng, màu nhạt, mặt tối.
- Sau: độ sáng gần bằng ảnh mẫu — mặt, áo, kệ sách và cả khung hình đều sáng rõ; trắng sạch, ít ám vàng; màu giàu và trung tính; nét hơn; da tự nhiên.
- Toàn thân, tay khoanh, vest, sơ mi, kệ sách, băng rôn giữ nguyên; chữ băng rôn đọc được.

**Kỹ thuật đã dùng:**
- Skill 2 bước, bước 2 truyền thêm ảnh mẫu (image-266775b5.png) làm entry hình ảnh trước text để làm mốc độ sáng — đúng như skill quy định ("nếu user có đưa ảnh mẫu độ sáng thì truyền thêm ảnh đó").

**Chi tiết bắt buộc phải giữ nguyên:**
- Mặt (tuyệt đối), tay khoanh, toàn thân, vest, sơ mi.
- Kệ sách, băng rôn, khung hình. Chỉ lấy ĐỘ SÁNG từ ảnh mẫu, không lấy tư thế/khung hình của ảnh mẫu.

---

## Cặp D — Xóa mụn (chuẩn xóa mụn, da mịn đẹp nhưng vẫn thật) — USER CHỐT

**Ảnh gốc:**
`workspace/user/media_library/image/IMG_8935.JPG` (nam trẻ, áo sơ mi trắng, nền tường trơn; mặt có mụn đỏ ở má/cằm)

**Ảnh sau chỉnh sửa (chuẩn xóa mụn):**
`/home/hatch/workspace/imagine_media/media-generation-portrait-img8935-step4-0-de2ce798-3af7-449b-a488-5b6a4df65c9c.webp` (204.458 byte)

**Phân tích sự khác biệt (gốc → sau):**
- Gốc: hơi tối, ám xám nhẹ, mụn đỏ rõ ở má và cằm, da hơi sần.
- Sau: sáng đều sạch; tường trắng tinh; áo sơ mi trắng sạch; **mụn hết hẳn (không còn nốt mụn hay vết thâm nào)**; da mịn, đều màu và đẹp nhưng vẫn giống da thật 100% (có vân, lỗ chân lông, không bóng sáp); sợi tóc và vân vải áo nét rõ.
- Mặt, biểu cảm, tóc, áo sơ mi, nền tường trơn và khung hình giữ nguyên y hệt.

**Kỹ thuật đã dùng:**
- Skill AI 3 bước (tông màu + làm sáng + nét vi mô) với câu xóa mụn trong prompt bước 1+2; sau bước 3 mụn còn sót vết mờ nên chạy thêm **Bước 4 (xóa mụn, tối đa 1 lần)** — xóa hết hẳn mụn và làm da mịn đều, nhưng vẫn giữ da thật.
- Bài học: bản bước 3 chỉ xóa được phần lớn mụn (user chê "xóa nhưng chưa hết hẳn, vẫn chưa đẹp, chưa mịn") — phải kiểm tra kỹ ở 100% và chạy Bước 4 cho đến khi mụn hết hẳn. Chuẩn cuối cùng: **mụn hết hẳn + da mịn đẹp nhưng vẫn thật**.

**Chi tiết bắt buộc phải giữ nguyên:**
- Mặt (tuyệt đối), biểu cảm, kiểu tóc.
- Áo sơ mi, nền tường trơn, khung hình.
- Nốt ruồi / tàn nhang / sẹo cũ (nếu có) — chỉ xóa mụn tạm thời.

---

## Cặp E — Chân dung studio giữ nền gốc — USER CHỐT

**Ảnh gốc:**
`workspace/user/media_library/image/8784a8b3e53701695826.jpg` (nam trẻ, áo sơ mi trắng nút đen, nền tường trơn; mụn đỏ nhiều ở trán)

**Ảnh sau chỉnh sửa thường (bước 3):**
`/home/hatch/workspace/imagine_media/media-generation-portrait-8784a8b3-step3-0-80056dfb-616e-45a7-97c7-a610a2411839.webp` — sáng đều sạch, mụn trán xóa hết hẳn, da mịn đẹp nhưng vẫn thật.

**Ảnh studio giữ nền gốc (chuẩn studio):**
`/home/hatch/workspace/imagine_media/media-generation-portrait-8784a8b3-studio-orig-0-e6699ffa-6176-46d9-aef9-24463eacc7ad.webp` (271.584 byte)

**Phân tích sự khác biệt (bản thường → bản studio):**
- Nền vẫn là tường trắng gốc, KHÔNG đổi thành phông tối.
- Chỉ ánh sáng trên người đổi thành kiểu studio: đèn chính mềm, đèn fill, đèn viền nhẹ tạo chiều sâu cho mặt và tóc — nhìn như chụp trong studio thật, nhưng nền vẫn là tường gốc.
- Mặt, biểu cảm, tóc, áo sơ mi (nút đen, sọc đen) giữ nguyên y hệt bản thường.

**Kỹ thuật đã dùng:**
- Từ bản bước 3, chạy thêm 1 lượt chỉ để đổi ánh sáng thành studio (prompt: "Apply professional studio lighting... Keep the original background exactly as it is — the plain light wall, unchanged").
- Bản studio phông tối (nền xám đậm, file `media-generation-portrait-8784a8b3-studio-0-9dd9d74c-2ddd-4c36-9179-91f9690edeb3.webp`) đã làm thử trước nhưng user KHÔNG chọn — chỉ làm kiểu studio khi user yêu cầu riêng, và luôn giữ nền gốc.

**Chi tiết bắt buộc phải giữ nguyên:**
- Mặt (tuyệt đối), biểu cảm, kiểu tóc, áo sơ mi.
- Nền gốc của hình (không thay phông studio).

---

## Cặp F — Ảnh 1 làm studio, vest mịn — USER DUYỆT

**Ảnh gốc:**
`workspace/user/media_library/image/2aOboRH4VYGd6oQ42hCFI2m2jvBtPijaG8xforIm.jpg` (ảnh 1 — nam trung niên, vest đen, tay chắp, đồng hồ đen, kính, tủ sách + băng rôn JCCH IT Group Football Event 2022; ảnh gốc tối, ám vàng, mềm)

**Ảnh studio cuối (vest mịn, chuẩn):**
`/home/hatch/workspace/imagine_media/media-generation-portrait-anh1-studio-smooth-0-620de127-d345-4051-95da-419d43552d1e.webp` (718.968 byte)

**Phân tích sự khác biệt (ảnh gốc → bản studio):**
- Sáng đều sạch, trắng trung tính, đúng chuẩn ánh sáng ảnh 2 (đồng sáng 3 hướng, chính diện +50%).
- Mặt, kính, đồng hồ, tư thế tay chắp, tủ sách, băng rôn giữ nguyên y hệt.
- Vest mịn đều như bản gốc — **không sọc ô vuông**.

**Bài học quan trọng:**
- Bản studio đầu (`media-generation-portrait-anh1-studio-final-0-835d2bdc-2dcb-41b1-be62-e73a7ed09d5f.webp`) bị user chê 07/12 ~10:39: "sao hình bị sọc ô vuông ??? ko mịn như bản gốc" — bước nét vi mô đã tạo vân vải dạng lưới ô vuông/moiré trên vest.
- Đã sửa bằng 1 lượt riêng chỉ để làm mịn vải (không đổi gì khác) → bản smooth được user duyệt 07/12 ~10:41: "ok, up vào skill".
- **Quy tắc:** vải vest/áo phải mịn đều như bản gốc, không thêm vân dệt dạng lưới, không tạo moiré. Bước nét vi mô chỉ làm rõ sợi tóc/gáy sách/chữ nhỏ, không tạo vân vải trên vest/áo. Kiểm tra vest ở 100% sau mỗi bước — thấy sọc ô vuông là lỗi, sửa ngay bằng 1 lượt riêng chỉ để làm mịn vải.

**Chi tiết bắt buộc phải giữ nguyên:**
- Mặt (tuyệt đối), kính, đồng hồ, biểu cảm, tư thế tay chắp, vest, áo sơ mi.
- Tủ sách, băng rôn, phòng (nền gốc).

---

## Cặp G — Ảnh sự kiện (không phải chân dung), mức sáng chuẩn — USER CHỐT

**Ảnh gốc:**
`workspace/user/media_library/image/0b3c3488-9141-4345-862f-ed1eabaffb6e.jpg` (phòng họp, 2 người thuyết trình ở bục, màn hình chiếu slide tiếng Việt + tiếng Nhật về nghiên cứu thời tiết; ảnh gốc hơi tối, ám xám, slide hơi mờ)

**Ảnh sau chỉnh sửa (chuẩn mức sáng ảnh cảnh):**
`/home/hatch/workspace/imagine_media/media-generation-scene-0b3c3488-brighter-0-0ee3ed5d-7e4c-4870-8be7-f55f4364dc0e.webp` (snapshot `16b4fc10-1090-43a6-bd7b-44da32715fc5:o8pm2u`)

**Phân tích sự khác biệt (gốc → sau):**
- Sáng đều cả khung hình, trắng sạch, màu trung tính giàu, chi tiết rõ; chữ trên slide đọc được rõ hơn; đèn trần không cháy sáng.
- Hai người thuyết trình (mặt, tư thế, quần áo), bục gỗ, màn hình và toàn bộ chữ trên slide, trần nhà, bàn ghế, laptop, máy chiếu, loa, dây cáp, kệ sách giữ nguyên y hệt.

**Kỹ thuật đã dùng:**
- 1 lượt nâng sáng + sạch màu + nét (`media-generation-scene-0b3c3488-enhance1-0-448bd74b-d0a5-4b16-a134-bf4e6dd2267d.webp`), rồi 1 lượt tăng sáng thêm theo yêu cầu user "sáng thêm chút" (bản brighter). Không chạy các bước chân dung (không khóa mặt, không xóa mụn, không làm trắng răng, không studio 3 điểm).

**Bài học thêm 07/12 ~13:16 — mặt người trong ảnh nhóm vẫn tối (ảnh nhóm bc530208):**
- Sau bản enhance1 của ảnh nhóm 7 người Sorimachi, user chê "mặt nguoi vẫn đen - cho ánh sáng để rõ mạt nguoi" — mặt 7 người vẫn tối dù toàn khung đã sáng (đứng trước banner sáng nên bị ngược sáng). Đã chạy thêm 1 lượt riêng chỉ để sáng mặt (`media-generation-scene-bc530208-faces-0-06b203de-eed6-4221-844f-f603786fab3e.webp`): thêm fill mềm lên mặt cả nhóm, mặt sáng rõ, vẫn đúng 7 người, không đổi nét mặt. **Quy tắc: ảnh nhóm sau khi nâng sáng toàn khung phải kiểm tra riêng mặt người — mặt còn tối thì chạy thêm lượt sáng mặt.**

**Bài học thêm 07/12 ~13:24 — khớp độ sáng theo ảnh mẫu user gửi (ảnh nhóm bc530208):**
- User gửi ảnh mẫu `workspace/user/media_library/image/image-de6fc507.png` (cùng ảnh nhóm, đã sáng sẵn) kèm "sáng như hình này". Đã truyền ảnh gốc làm canvas + ảnh mẫu làm entry hình ảnh thứ hai, prompt ghi rõ chỉ lấy ĐỘ SÁNG và độ nét của ảnh mẫu → bản cuối `media-generation-scene-bc530208-refbright-0-52eb877c-0928-4353-b2b6-359d6ea06034.webp` (snapshot `9e9826f4-642e-454d-9ab4-446e49778b20:049kjz`): sáng tươi đều như ảnh mẫu, mặt rõ, banner giữ nguyên. Ảnh mẫu cùng ảnh/tư thế/khung hình với ảnh gốc thì an toàn; ảnh mẫu khác tư thế/khung hình thì chỉ mô tả độ sáng bằng chữ, không truyền ảnh mẫu vào.

**User chốt 07/12 ~13:14-13:15:** "sau này khong phải chân dung thì nhớ chỉnh theo mức độ sáng thế này" → "cái này OK nhớ ghi nhớ nhé". **Đây là mức sáng chuẩn cho mọi ảnh không phải chân dung sau này** (ảnh sự kiện, phòng họp, phong cảnh, ảnh nhóm).

**Chi tiết bắt buộc phải giữ nguyên:**
- Mọi người trong ảnh (mặt, tư thế, quần áo).
- Mọi chữ trên màn hình/slide/bảng (không viết lại, không bịa chữ).
- Bố cục phòng, đồ vật; không thêm/bớt người hay vật.

---

## Quy tắc rút ra từ thư viện

1. Chuẩn đẹp = cặp A (ảnh 2). Mọi ảnh sau này đều đối chiếu với ảnh 2.
2. Mặt giữ nguyên tuyệt đối — kiểm tra đầu tiên, không đạt thì không gửi.
3. Ánh sáng phải thật như máy cơ chuyên nghiệp, không lố.
4. Chỉ mô tả chuẩn đẹp bằng chữ; không truyền ảnh tham chiếu có tư thế/khung hình khác.
5. Ảnh tham chiếu độ sáng chỉ dùng khi user đưa trong lượt đó, và chỉ lấy độ sáng.
6. Chuẩn xóa mụn = cặp D (IMG_8935 bước 4): mụn phải hết hẳn, da mịn đẹp nhưng vẫn giống da thật 100%.
7. Chuẩn studio = cặp E (8784a8b3 studio giữ nền gốc): ánh sáng studio 3 điểm, nền gốc giữ nguyên, không thay phông tối.
8. Mọi hình đều không được sọc ô vuông — cặp F (ảnh 1 studio mịn) là mốc đối chiếu. Áp dụng cho mọi loại áo và mọi loại hình (chân dung, phong cảnh, bất kỳ hình nào).
9. Mức sáng chuẩn cho ảnh không phải chân dung = cặp G (0b3c3488 bản brighter): sáng đều cả khung, trắng sạch, chữ trên màn hình đọc được, đèn không cháy. Không chạy các bước chân dung cho ảnh cảnh.
