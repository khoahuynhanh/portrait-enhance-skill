# 09 — Identity Preservation (Giữ nguyên danh tính khuôn mặt)

Giữ khuôn mặt người giống hệt bản gốc khi chỉnh bằng AI — vì sao AI vẽ lại mặt, cách prompt để khóa mặt, và cách kiểm tra mặt không đổi.

## Nguyên tắc cốt lõi

- **AI không sửa pixel như Clone Stamp — nó vẽ lại toàn bộ ảnh.** "An AI restore doesn't repair pixels the way the Clone Stamp does. It looks at the whole photo and draws a clean version of what it thinks is there."
- Các editor/enhancer generative là **diffusion / predictive model**: khi chi tiết thiếu (mờ, hư, độ phân giải thấp, mặt nhỏ), chúng tạo ra khuôn mặt trông **hợp lý** (plausible), không nhất thiết là mặt trong ảnh. "When they're given a blurry or damaged face, they produce a face that looks plausible, and that isn't always the face that was in the photo. When the photo has plenty of detail, the plausible face and the real one are usually the same."
- Editor kiểu Gemini / ChatGPT "don't upscale your photo, they redraw it using it as a reference — the photo works like part of the prompt. Results look great, but small details can change."
- **Multi-turn drift tích lũy:** đổi nền có thể giữ được mặt, đổi ánh sáng có thể làm mũi hẹp lại, yêu cầu làm đẹp có thể làm mất nếp cười đặc trưng. Bản cuối không phải điểm khởi đầu đúng để sửa — quay về bản sửa tốt đầu tiên hoặc bản gốc.
- Bảo vệ danh tính nằm ở prompt **cộng** một phương án không-AI dự phòng (mask / adjustment layer) **cộng** kiểm tra song song ở 100%.

## Quy trình chuẩn

### Kỹ thuật prompt bảo vệ danh tính

Công thức từ hướng dẫn prompting chính thức của Google (được trích trong nhiều guide):

> "Using the provided image, change only the [specific element] to [new element/description]. Keep everything else in the image exactly the same, preserving the original style, lighting, and composition."

Các quy tắc thực hành rút ra từ guide của Google và các guide thực tế:

1. **Nói rõ cái gì đổi VÀ cái gì giữ, bằng câu đầy đủ, bắt đầu bằng động từ mạnh.** "Editing requires a different mindset than generating. You already have a base image; your prompt needs to focus on what is changing and what is staying the same. Be explicit about what to keep exactly the same."
2. **Công thức "change only X" + danh sách thuộc tính bị khóa.** Ví dụ: "Using the provided image, change only the mage's red cloak and hood to deep midnight blue with silver trim. Keep everything else exactly the same: his face, pose, staff and its flame, the ruined castle, the sunset sky and the painterly style." Một hướng dẫn trần ("make the cloak blue") còn làm đá quý chuyển sapphire và ủng / giáp tay chuyển bạc; prompt có phạm vi thì không.
3. **Kể tên từng nét cần giữ — đừng chỉ nói "keep the face".** Mô tả chi tiết các điểm quan trọng, rồi "Ensure that the features of [element] remain completely unchanged." Với một người: kể tên mắt, lông mày, mũi, môi, đường hàm, chân tóc / ngôi tóc, biểu cảm, texture da, nốt ruồi / tàn nhang, kính, quần áo.
4. **Một thay đổi mỗi lượt, làm nhiều lượt.** "Edit in multiple turns for complex changes. Make one adjustment at a time and feed the result back in — so each step alters its target while preserving everything else."
5. **Gán mỗi ảnh một vai trò (multi-image).** "Image 1 is the identity source. Image 2 is the target photo. Replace the person in Image 2 with the identity of the person in Image 1. Keep everything else in Image 2 exactly the same, preserving the original pose, clothing, lighting, camera angle, background, and composition." Thêm phạm vi: "Change only the face and facial features; keep the body, hair outline, clothing, pose, and background from Image 2."
6. **Mô tả trạng thái mong muốn thay vì phủ định** ("make the background plain warm-grey" tốt hơn "don't change the background" — model xử lý mô tả tích cực tốt hơn).
7. **Dùng phương pháp không-AI khi chỉ cần đổi một thuộc tính.** Muốn đen trắng thì dùng grayscale adjustment; muốn nền mới thì select riêng nền; muốn outfit mới thì giữ mặt ngoài vùng chỉnh. "If color was your only goal, keep the original and apply a black-and-white adjustment in your photo editor. That gives you control over tone while preserving the placement of every facial detail."
8. **Đưa cho model nguồn tốt nhất:** ảnh nét, mặt chính diện hoặc ba phần tư, sáng đều, scan ≥600 DPI. "Don't fix anything first. Give the AI the photo as it is, not a sharpened or filtered copy."
9. **Yêu cầu kiểm tra trong prompt / workflow:** "Compare the face with the original and tell me what you had to guess." / "Keep the person's face, expression, hair and clothes exactly the same."
10. **Upscale cuối cùng, và giữ khuôn mặt đã phục hồi qua các lượt sau:** phục hồi mặt trước, rồi đặt lại khuôn mặt đó lên trên mọi lượt tạo phong cách sau.

### Cách kiểm tra mặt không đổi

1. **So sánh song song, cùng kích thước, ở 100%:** đặt mặt đã phục hồi cạnh bản gốc, hoặc bật/tắt layer đã phục hồi.
2. **Kiểm tra 5 nét một lúc:** mắt (hình dáng, kích thước, khoảng cách, không tự nhiên sáng/tròn hơn), lông mày, mũi (sống mũi + đầu mũi), môi / miệng (độ rộng, hình môi, không thêm nụ cười mới), đường hàm / cằm. Cộng thêm: chân tóc / ngôi tóc, tuổi (nếp nhăn / texture vẫn khớp), biểu cảm (nghiêm vẫn nghiêm), dấu vết vĩnh viễn.
3. **Identity anchors — ghi trước khi nhìn bản sửa:** viết ra một tập nhỏ các đặc điểm riêng biệt, nhìn thấy được, dự kiến còn sau khi sửa (đường mí mắt, lông mày không đối xứng, hình sống mũi / đầu mũi, hình môi, đường cằm, vị trí tương đối, một dấu vĩnh viễn). So sánh hình thái — hình dáng, diện mạo, đối xứng, vị trí, tỉ lệ tương đối — không chỉ cảm giác chung chung. Một khuôn mặt quen có thể trông hợp lý ngay cả khi mí mắt / mũi / miệng đã lặng lẽ thay đổi.
4. **So với ảnh khác của cùng người** nếu có — ảnh khác cho thấy hư hại đã che mất điều gì.
5. **Điểm face-similarity (nếu có):** so với bản gốc. Trong test Neurohive, plain upscaling đạt 0.86 làm baseline; thứ gì thấp hơn hẳn mức đó là đã drift. Không có ngưỡng phổ quát nào được kiểm chứng; dùng làm cờ cảnh báo tương đối, không phải bằng chứng.
6. **Tìm bản đầu tiên bị lệch:** xếp bản gốc + các bản đã lưu theo thứ tự, ghi nhãn mỗi bản đã đổi gì; nếu drift xuất hiện ở bước 3, quay về bước 1 / bản gốc và yêu cầu nhỏ hơn.
7. **Phân biệt "không quen" với "không chính xác":** góc mới, biểu cảm mới hay setup ánh sáng mới có thể khiến một bức ảnh chính xác vẫn thấy lạ — so sánh tương đương trước khi kết luận model đã đổi mặt.

## Lỗi thường gặp

- Chỉ nói "keep the face" mà không kể tên từng nét cần giữ.
- Nhiều thay đổi trong một lượt rồi không biết lượt nào làm lệch mặt.
- Sửa tiếp từ bản cuối đã drift thay vì quay về bản tốt đầu tiên / bản gốc.
- Dùng generative editor cho ảnh mặt nhỏ / mờ / hư nặng rồi tin mặt trả về là mặt thật.
- Dùng phủ định trong prompt ("don't change the face") thay vì mô tả trạng thái mong muốn.
- Kiểm tra bằng cảm giác chung ("trông giống") thay vì soi từng nét ở 100%.
- Dùng AI để đổi một thuộc tính duy nhất (đen trắng, nền) trong khi chỉnh không-AI làm được chính xác hơn.

## Áp dụng cho skill portrait-enhance

- Đây là luật nền của skill: mặt nhân vật giữ nguyên tuyệt đối — prompt 2 bước của skill dùng đúng công thức "Change only X. Keep everything else exactly the same" và kể tên từng nét mặt riêng lẻ để khóa mặt.
- Mỗi lượt chỉnh chỉ một thay đổi có phạm vi rõ; kiểm tra song song ở 100% (5 nét: mắt, lông mày, mũi, môi, hàm) trước khi làm bước tiếp theo.
- Nếu một lượt làm lệch mặt, quay về bản gốc / bản tốt trước đó và yêu cầu nhỏ hơn — không sửa chồng lên bản đã drift.

## Nguồn

- https://radbin.ai/blog/restore-old-photos-without-changing-the-face/
- https://alliswellphoto.com/guides/ai-vs-human-photo-restoration/
- https://neurohive.io/en/ai-apps/ai-photo-enhancer-apps-review-improve-image-quality-online-for-free/
- https://queststudio.io/blog/ai-photo-face-identity-drift-fix
- https://www.simpligen.io/prompting-guides/gemini-image-edit
- https://help.layer.ai/articles/8598436488-prompt-gemini-for-image-editing
- https://blog.laozhang.ai/en/posts/nano-banana-pro-person-swap-prompt
- https://civitai.com/ecosystems/nano-banana
- https://grasp.study/courses/014c2b22-6373-4afa-8c3d-aafc0311a3e8/modules/53bb7337-f6d1-4a3f-84ae-d5c5b1449ef5/lessons/a5c3574a-a877-45e4-abde-29dbdcc8fa3e
