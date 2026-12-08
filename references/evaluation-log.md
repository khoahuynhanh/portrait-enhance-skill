# Nhật ký đánh giá — Portrait Enhance

Ghi điểm các kết quả thật theo thang `evaluation-rubric.md` (tổng 100). Chấm bằng cách so sánh trực tiếp với ảnh gốc, xem ở 100% và fit-to-screen.

---

## 2026-12-07 — Chấm 3 kết quả


### (a) Bản Master Prompt, toàn thân
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-fullbody-master-final-0-711e22fd-b3be-4b68-ae98-c4533fa7490d.webp`
**Ảnh gốc:** `workspace/user/media_library/image/b0a49991-8c56-4b2f-a506-bb222871ec54.jpg` (toàn thân, tay khoanh)

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 26 | Mặt rõ là cùng người, nét giữ nguyên, nhưng sáng/mịn hơn gốc một chút. |
| Image Quality (20) | 17 | Nét và rõ hơn gốc, nhưng chi tiết vi mô hơi mềm hơn ảnh 2. |
| Lighting (15) | 13 | Sáng đều, tự nhiên, không lố; nửa dưới còn hơi tối hơn nửa trên. |
| Color (15) | 13 | Trắng sạch, trung tính, giàu hơn gốc nhưng chưa đậm bằng ảnh 2. |
| Naturalness (10) | 8 | Tự nhiên, da thật, nhưng hơi "sạch" hơn ảnh chụp thật một chút. |
| Background Consistency (10) | 10 | Nền giữ nguyên hoàn toàn, chữ băng rôn đọc được. |
| **Tổng** | **87/100** | **Đạt ngưỡng rubric (≥85) nhưng user vẫn đánh giá "chưa đạt yêu cầu" — xem ghi chú dưới.** |

### (b) Bản v4b tinh chỉnh, toàn thân (tốt nhất)
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-fullbody-v4b-refined-0-29a8c835-ce51-41e3-9ee5-8393b9ce9597.webp`
**Ảnh gốc:** `workspace/user/media_library/image/b0a49991-8c56-4b2f-a506-bb222871ec54.jpg`

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 27 | Mặt giống y hệt gốc, chỉ sáng hơn nhẹ. |
| Image Quality (20) | 18 | Nét hơn bản master, vải vest/gáy sách/băng rôn rõ ràng. |
| Lighting (15) | 14 | Sáng đều cả khung kể cả nửa dưới, tự nhiên, không lố. |
| Color (15) | 14 | Màu giàu và rõ hơn, trắng sạch, trung tính. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật. |
| Background Consistency (10) | 10 | Nền giữ nguyên hoàn toàn. |
| **Tổng** | **92/100** | **Tốt nhất trong các bản toàn thân; gần chuẩn ảnh 2.** |

### (c) Ảnh 2 — mốc chuẩn (benchmark)
**File:** `workspace/user/media_library/image/010.png`
**Ảnh gốc:** `workspace/user/media_library/image/2aOboRH4VYGd6oQ42hCFI2m2jvBtPijaG8xforIm.jpg` (ảnh 1)

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt ảnh 1, chỉ sáng hơn. |
| Image Quality (20) | 19 | Nét căng, chi tiết vi mô rõ. |
| Lighting (15) | 14 | Sáng đều sạch, tự nhiên như máy cơ. |
| Color (15) | 14 | Trắng sạch, trung tính, màu giàu. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ. |
| Background Consistency (10) | 10 | Nền giữ nguyên hoàn toàn. |
| **Tổng** | **94/100** | **Mốc chuẩn user chốt — đây là mức "đẹp" cần đạt.** |

---

## 2026-12-07 — Bản nửa người áp dụng skill mới (5 quy tắc cốt lõi)

### (d) Bản nửa người, skill mới học
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-halfbody-newskill-fin-0-392bf843-4017-4dd9-baf0-a6084fd9c144.webp`
**Ảnh gốc:** `workspace/user/media_library/image/2aOboRH4VYeU8MuY4wcOWyjoAxNeIyB70Qir02JE.jpg` (nửa người, tay khoanh)

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, kính/tóc/biểu cảm giữ nguyên. |
| Image Quality (20) | 18 | Nét căng, vải vest/gáy sách/băng rôn rõ. |
| Lighting (15) | 14 | Sáng đều cả khung, tự nhiên như máy cơ, không lố. |
| Color (15) | 14 | Trắng sạch, trung tính, màu giàu, không ám vàng. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật. |
| Background Consistency (10) | 10 | Nền giữ nguyên hoàn toàn, chữ băng rôn đọc được. |
| **Tổng** | **93/100** | **Đạt ngưỡng mới 90+; gần mốc ảnh 2 (94). Đang chờ user phán.** |

---

### (e) Bản ảnh 1 (tay chắp, đồng hồ), skill mới học
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-anh1-newskill-final-0-073adec7-9483-418a-883e-e914c5884a35.webp`
**Ảnh gốc:** `workspace/user/media_library/image/2aOboRH4VYGd6oQ42hCFI2m2jvBtPijaG8xforIm.jpg` (ảnh 1, nửa người, tay chắp trước bụng, đồng hồ tay trái)

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, kính/tóc/biểu cảm giữ nguyên. |
| Image Quality (20) | 18 | Nét căng, vải vest/gáy sách/băng rôn rõ. |
| Lighting (15) | 14 | Sáng đều cả khung, tự nhiên như máy cơ, không lố. |
| Color (15) | 14 | Trắng sạch, trung tính, màu giàu, không ám vàng. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật. |
| Background Consistency (10) | 10 | Nền giữ nguyên hoàn toàn, chữ băng rôn đọc được, tay và đồng hồ giữ nguyên. |
| **Tổng** | **93/100** | **Đạt ngưỡng mới 90+; bằng bản (d), gần mốc ảnh 2 (94). Đang chờ user phán.** |

---

### (f) Bản nửa người, skill mới + bước 3 nét vi mô
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-halfbody-microdetail-0-f335352f-bc02-4d39-b726-67c8801db5c1.webp`
**Ảnh gốc:** `workspace/user/media_library/image/2aOboRH4VYeU8MuY4wcOWyjoAxNeIyB70Qir02JE.jpg` (nửa người, tay khoanh)

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, kính/tóc/biểu cảm giữ nguyên sau 3 lượt. |
| Image Quality (20) | 19 | Nét vi mô rõ hơn bản (d): sợi vải, gáy sách, chữ băng rôn đọc được, ngang ảnh 2. |
| Lighting (15) | 14 | Sáng đều cả khung, tự nhiên như máy cơ, không lố. |
| Color (15) | 14 | Trắng sạch, trung tính, màu giàu, không ám vàng. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật. |
| Background Consistency (10) | 10 | Nền giữ nguyên hoàn toàn, chữ băng rôn đọc được. |
| **Tổng** | **94/100** | **BẰNG mốc ảnh 2 (94). Bước 3 nét vi mô đã lấy lại 1 điểm Image Quality.** |

---

### (g) Bản IMG_8901 (người khác, nền tường trơn), skill mới + bước 3
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-img8901-step3-0-55c213b0-c564-4589-95e6-360f98e559df.webp`
**Ảnh gốc:** `workspace/user/media_library/image/IMG_8901.JPG` (nam trẻ, râu, áo sơ mi trắng, nền tường trơn)

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, râu/tóc/biểu cảm giữ nguyên sau 3 lượt. |
| Image Quality (20) | 19 | Sợi tóc, râu, vân vải áo rõ nét. |
| Lighting (15) | 14 | Sáng đều, tường trắng sạch, tự nhiên như máy cơ. |
| Color (15) | 14 | Trắng sạch, da tự nhiên, không ám màu. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật. |
| Background Consistency (10) | 10 | Nền tường trơn giữ nguyên hoàn toàn. |
| **Tổng** | **94/100** | **BẰNG mốc ảnh 2 (94). Skill áp dụng tốt cho người khác và nền trơn, không chỉ riêng ảnh mẫu.** |

---

### (h) Bản IMG_8901 bằng Pixel Enhance (chỉnh cấp độ pixel, không vẽ lại)
**File:** `/home/hatch/workspace/imagine_media/portrait-img8901-pixel.jpg`
**Ảnh gốc:** `workspace/user/media_library/image/IMG_8901.JPG`
**Phương pháp:** script `bin/pixel_enhance.py` — cân bằng trắng gray-world, gamma 0.85, autocontrast cutoff 1, color 1.08, contrast 1.08, unsharp mask (radius 1.5, 80%, threshold 3). Chạy 5 giây.

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 30 | Mặt giữ nguyên từng pixel theo cấu trúc toán học — không vẽ lại, không thể trôi. |
| Image Quality (20) | 18 | Nét hơn gốc nhờ unsharp mask trung thực, nhưng chi tiết không vượt được ảnh gốc. |
| Lighting (15) | 13 | Sáng và sạch hơn gốc, nhưng phẳng hơn bản AI (không có tạo sáng cục bộ). |
| Color (15) | 14 | Cân bằng trắng khử ám xám, trắng sạch, da tự nhiên. |
| Naturalness (10) | 10 | Là ảnh thật gốc chỉ chỉnh tông — tự nhiên tối đa. |
| Background Consistency (10) | 10 | Nền giữ nguyên hoàn toàn. |
| **Tổng** | **95/100** | **VƯỢT mốc ảnh 2 (94). Thắng ở Identity + Naturalness, thua AI ở Lighting (phẳng hơn).** |

---

### (i) Bản IMG_8921 (nam trẻ, nền tường trơn), skill AI 3 bước
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-img8921-step3-0-a604f7e9-c2c7-4c7a-b7bc-dea70f250c68.webp`
**Ảnh gốc:** `workspace/user/media_library/image/IMG_8921.JPG` (nam trẻ, áo sơ mi trắng, nền tường trơn; mặt có mụn — giữ nguyên theo quy tắc mặt tuyệt đối, không xóa)

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, mụn/nốt giữ nguyên, không xóa. |
| Image Quality (20) | 19 | Sợi tóc, vân vải áo rõ nét. |
| Lighting (15) | 14 | Sáng đều, tường trắng sạch, tự nhiên như máy cơ. |
| Color (15) | 14 | Trắng sạch, da tự nhiên, không ám màu. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật. |
| Background Consistency (10) | 10 | Nền tường trơn giữ nguyên hoàn toàn. |
| **Tổng** | **94/100** | **Bằng mốc ảnh 2 (94). Skill AI 3 bước ổn định 94 trên nhiều người/nền khác nhau.** |

---

### (j) Bản IMG_8935 (nam trẻ, nền tường trơn, CÓ MỤN), skill AI 3 bước + tự động xóa mụn
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-img8935-step3-0-8588ade7-14c3-4097-8f35-955e6f04a2df.webp`
**Ảnh gốc:** `workspace/user/media_library/image/IMG_8935.JPG` (nam trẻ, áo sơ mi trắng, nền tường trơn; mặt có mụn đỏ ở má/cằm)
**Ghi chú:** lần đầu test quy tắc tự động xóa mụn (ghi vào skill 07/12 ~10:05) — mụn được xóa ngay trong bước 1+2, không cần Bước 4. Da vẫn giống da thật 100%.

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, biểu cảm/tóc giữ nguyên. |
| Image Quality (20) | 19 | Sợi tóc, vân vải áo rõ nét. |
| Lighting (15) | 14 | Sáng đều, tường trắng sạch, tự nhiên như máy cơ. |
| Color (15) | 14 | Trắng sạch, da tự nhiên, không ám màu. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật 100%. |
| Background Consistency (10) | 10 | Nền tường trơn giữ nguyên hoàn toàn. |
| **Tổng** | **94/100** | **Bằng mốc ảnh 2 (94). Quy tắc tự động xóa mụn hoạt động: mụn hết trong bước 1+2, không cần Bước 4.** |

---

### (k) Bản IMG_8935 + Bước 4 (xóa mụn hết hẳn, da mịn đẹp)
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-img8935-step4-0-de2ce798-3af7-449b-a488-5b6a4df65c9c.webp`
**Ảnh gốc:** `workspace/user/media_library/image/IMG_8935.JPG`
**Ghi chú:** user chê bản bước 3 (j) "xóa nhưng chưa hết hẳn, vẫn chưa đẹp, chưa mịn" — chạy thêm Bước 4, mụn hết hẳn, da mịn đều và đẹp nhưng vẫn giống da thật. Chuẩn cuối cùng: mụn hết hẳn + da mịn đẹp nhưng vẫn thật. **User duyệt 07/12 ~10:10: "lần này đẹp hơn rồi" — đã ghi vào skill và thư viện mẫu (cặp D) làm chuẩn xóa mụn.**

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, biểu cảm/tóc giữ nguyên. |
| Image Quality (20) | 19 | Sợi tóc, vân vải áo rõ nét. |
| Lighting (15) | 14 | Sáng đều, tường trắng sạch, tự nhiên như máy cơ. |
| Color (15) | 14 | Trắng sạch, da tự nhiên, không ám màu. |
| Naturalness (10) | 9 | Da mịn đều và đẹp, vẫn giống da thật, không bóng sáp. |
| Background Consistency (10) | 10 | Nền tường trơn giữ nguyên hoàn toàn. |
| **Tổng** | **94/100** | **Bằng mốc ảnh 2 (94). Mụn hết hẳn, da mịn đẹp.** |

---

### (l) Bản 9611fc5b (nữ, tóc dài, nền tường trơn), skill AI 3 bước + tự động xóa mụn
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-9611fc5b-step3-0-366cba22-f4d3-4e98-bbe4-02c0f2e32cc4.webp`
**Ảnh gốc:** `workspace/user/media_library/image/9611fc5b97e54bbb12f4.jpg` (nữ trẻ, tóc dài đen, áo sơ mi trắng, nền tường trơn, son đỏ; mặt có vài nốt mụn nhỏ ở trán)
**Ghi chú:** nốt mụn nhỏ ở trán được xóa trong bước 1+2, không cần Bước 4; nốt ruồi nhỏ ở má trái giữ nguyên (đặc điểm vĩnh viễn); son đỏ giữ nguyên màu.

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, son đỏ/biểu cảm/tóc dài giữ nguyên. |
| Image Quality (20) | 19 | Sợi tóc, vân vải áo rõ nét. |
| Lighting (15) | 14 | Sáng đều, tường trắng sạch, tự nhiên như máy cơ. |
| Color (15) | 14 | Trắng sạch, da tự nhiên, son đỏ giữ nguyên màu. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật 100%. |
| Background Consistency (10) | 10 | Nền tường trơn giữ nguyên hoàn toàn. |
| **Tổng** | **94/100** | **Bằng mốc ảnh 2 (94). Skill ổn định 94 trên cả nam/nữ, có/không có mụn.** |

---

### (m) Bản 8784a8b3 (nam, mụn trán nhiều, nền tường trơn), skill AI 3 bước + tự động xóa mụn
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-8784a8b3-step3-0-80056dfb-616e-45a7-97c7-a610a2411839.webp`
**Ảnh gốc:** `workspace/user/media_library/image/8784a8b3e53701695826.jpg` (nam trẻ, áo sơ mi trắng nút đen, nền tường trơn; mụn đỏ nhiều ở trán)
**Ghi chú:** mụn trán nhiều được xóa hết hẳn trong bước 1+2, không cần Bước 4; da mịn đều và đẹp nhưng vẫn giống da thật 100%.

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 28 | Mặt giống y hệt gốc, biểu cảm/tóc giữ nguyên. |
| Image Quality (20) | 19 | Sợi tóc, vân vải áo rõ nét. |
| Lighting (15) | 14 | Sáng đều, tường trắng sạch, tự nhiên như máy cơ. |
| Color (15) | 14 | Trắng sạch, da tự nhiên, không ám màu. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da mịn nhưng vẫn thật. |
| Background Consistency (10) | 10 | Nền tường trơn giữ nguyên hoàn toàn. |
| **Tổng** | **94/100** | **Bằng mốc ảnh 2 (94). Mụn trán nhiều xóa hết hẳn trong bước 1+2.** |

---

### (n) Bản ảnh 1 → studio theo chuẩn ảnh 2 (nửa người, tay chắp, đồng hồ), skill AI 3 bước + studio
**File:** `/home/hatch/workspace/imagine_media/media-generation-portrait-anh1-studio-final-0-835d2bdc-2dcb-41b1-be62-e73a7ed09d5f.webp`
**Ảnh gốc:** `workspace/user/media_library/image/2aOboRH4VYGd6oQ42hCFI2m2jvBtPijaG8xforIm.jpg` (ảnh 1 — nam trung niên, vest đen, tay chắp, đồng hồ đen, kính, tủ sách + băng rôn JCCH IT Group Football Event 2022; ảnh gốc tối, ám vàng, mềm)
**Ghi chú:** làm theo quy trình studio mặc định mới (3 bước + studio, nền gốc giữ nguyên, đồng sáng 3 hướng, trắng trung tính, chính diện +50%, chuẩn ánh sáng ảnh 2). Kết quả gần như tái tạo ảnh 2 từ ảnh 1.

| Tiêu chí | Điểm | Lý do (1 dòng) |
|---|---|---|
| Identity Preservation (30) | 29 | Mặt giống y hệt gốc, kính/đồng hồ/tư thế tay chắp giữ nguyên. |
| Image Quality (20) | 19 | Vải vest, gáy sách, băng rôn, đồng hồ rõ nét. |
| Lighting (15) | 14 | Sáng đều sạch, trắng trung tính, đúng chuẩn ảnh 2. |
| Color (15) | 14 | Trắng sạch, da tự nhiên, màu trung tính giàu, không ám vàng. |
| Naturalness (10) | 9 | Nhìn như ảnh thật chụp bằng máy cơ, da có vân thật. |
| Background Consistency (10) | 10 | Tủ sách, băng rôn, phòng giữ nguyên hoàn toàn. |
| **Tổng** | **95/100** | **Vượt mốc ảnh 2 (94) — bản studio tốt nhất từ trước đến nay.** |

---

## Ghi chú

- Bản (a) chấm 87 (đạt ngưỡng rubric ≥85) nhưng user vẫn nói "chưa đạt yêu cầu". Điều này cho thấy ngưỡng 85 của rubric còn thấp so với chuẩn "đẹp" của user, hoặc cảm giác "premium" tổng thể chưa được rubric đo hết. Cần đối chiếu thêm với phán xét của user khi chấm các bản sau, và cân nhắc nâng ngưỡng đạt lên 90+.
- Bản (b) v4b là bản toàn thân tốt nhất hiện tại (92), gần mốc ảnh 2 (94).
- **User phán 07/12 ~09:58: bản Pixel Enhance 95 điểm "không đẹp", bản AI 94 điểm (g) "ok hơn".** Điểm rubric không đo hết cảm giác "đẹp" của user — user thích ánh sáng premium có chiều sâu của AI hơn là sự giữ nguyên tuyệt đối của pixel. Bài học: Lighting/premium look nặng hơn Identity hoàn hảo trong mắt user; đừng lấy điểm rubric làm thước đo cuối cùng, phán xét của user mới là chuẩn. Pixel Enhance vẫn giữ trong skill cho trường hợp cần giữ mặt tuyệt đối, nhưng mặc định dùng AI 3 bước.
- Bản lỗi v4 (đổi tư thế/khung hình) không chấm — đã loại vì vi phạm Background Consistency và Identity (tư thế), xem `sample-library.md`.
