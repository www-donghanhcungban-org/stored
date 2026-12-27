---
name: kho-marketing-seo
description: "Giúp trang được tìm thấy, được AI trích dẫn đúng và thuyết phục được người mua: tìm lý do tụt hạng, đẩy trang sắp lên trang đầu, title, nội dung, trang tạo hàng loạt, SEO địa phương, GEO, trang đích, bài mạng xã hội, câu quảng cáo có bằng chứng. Dùng khi trang không lên Google, mất lượt truy cập, ChatGPT không nhắc hoặc nói sai về mình, hỏi có cần llms.txt, FAQ schema, viết landing, bài bán hàng, bài đăng Facebook, văn đọc như máy viết. Sửa mã và tốc độ web dùng kho-frontend; hình thức trang dùng kho-thiet-ke-ui; hreflang dùng kho-mau-ngon-ngu; văn đọc như dịch dùng kho-viet-nam. Keywords: SEO, GEO, AI Overviews, copywriting, landing page, title tag, schema, social media."
---

# Nội dung tiếp thị, SEO, được AI trích dẫn

Trang chỉ được phép nói điều **chứng minh được**, và nói điều đó ở chỗ máy lẫn người đều đọc được. Phần lớn việc "tối ưu" là sửa một chỗ hỏng hoặc bổ sung một dữ kiện thật, rồi đợi.

## Chọn nhánh

| Tình huống | Đọc |
|---|---|
| Trang không có trên Google, tụt đột ngột, đổi tên miền, đa ngôn ngữ, schema | [kỹ thuật SEO](references/ky-thuat-seo.md) |
| Đã có hạng mà chưa cao, viết bài mới, tạo nhiều trang, cửa hàng địa phương | [nội dung và đẩy hạng](references/noi-dung-va-thu-hang.md) |
| ChatGPT, Gemini, Perplexity không nhắc hoặc nói sai, `llms.txt`, chặn bot AI | [được AI trích dẫn](references/duoc-ai-trich-dan.md) |
| Trang đích, câu bán hàng, bài mạng xã hội, sửa văn máy | [viết bán hàng](references/viet-ban-hang.md) |

Trang chưa vào được chỉ mục thì mọi nhánh khác vô ích; kiểm nhánh đầu trước.

## Quy trình

1. **Chốt một việc người đọc sẽ làm** và trang nào nhận việc đó: gọi, đặt lịch, mua, đăng ký.
   Xong khi: có một câu "người X đang gặp Y, tới trang Z để làm W", và biết con số hiện tại của W hoặc ghi là chưa đo.
2. **Lấy dữ kiện trước, viết sau.** Lời khách nguyên văn, giá, điều kiện, số đo, thứ được phép dùng tên.
   Xong khi: mỗi khẳng định định viết có nguồn; phần thiếu nằm trong danh sách `[CẦN: …]` gửi chủ dự án.
3. **Kiểm đường vào.** Lưu HTML máy chủ trả về và `robots.txt`, chạy `python3 scripts/soi_trang.py trang.html=<url> --robots robots.txt`.
   Xong khi: không còn LỖI, hoặc từng LỖI có người nhận sửa; đã nói rõ phần chưa kiểm được (header, CDN, Search Console).
4. **Nêu lý do trước khi sửa.** Tụt vì đâu, ba trang đứng trên hơn ở điểm nào, câu trả lời AI lấy từ nguồn nào.
   Xong khi: có một lý do chỉ được vào bằng chứng; không có thì ghi "chưa rõ" và không viết lại trang.
5. **Sửa ít nhất đủ lấp chỗ hở**, giữ địa chỉ và phần đang tốt.
   Xong khi: danh sách trước và sau chỉ chứa thay đổi có lý do ở bước 4.
6. **Soát câu chữ.** Lọc từng câu, từng dòng CHỨNG MINH script in ra, dấu vết máy viết, lời trích và con số so với bản gốc.
   Xong khi: không câu nào thiếu nguồn, kể cả title, thẻ meta và JSON-LD.
7. **Ghi mốc và hẹn ngày đọc.** 28 ngày trước, ngày sửa, nhóm trang không sửa để so.
   Xong khi: có ngày đọc cách 3–4 tuần và quy tắc dừng sau hai lượt không nhúc nhích.

## Bẫy

- Đặt `noindex` rồi cấm luôn trong `robots.txt`: bot không đọc được `noindex`, trang vẫn hiện.
- Chặn `GPTBot` rồi kết luận mất chỗ trên ChatGPT, hoặc cho `GPTBot` vào để "được trích dẫn". Tìm kiếm là `OAI-SearchBot`. Tương tự `Google-Extended` không liên quan AI Overviews.
- Viết nhóm riêng cho một bot trong `robots.txt` mà quên chép các dòng cấm chung: nhóm riêng thay hẳn nhóm `*`.
- Khuyên thêm `llms.txt`, `FAQPage`, cắt nhỏ bài để lên AI Overviews. Google ghi không cần; FAQ hết hiện từ 07/05/2026.
- Dùng `curl` không thấy JSON-LD rồi báo "không có schema": nó có thể do JavaScript chèn.
- Tưởng được dẫn nguồn là được khuyên dùng. Bài tự xếp mình hạng 1 hay nuôi đối thủ.
- Lấy số của bên bán công cụ ("tăng 40% trích dẫn") làm lời hứa. Phần lớn là tương quan, và hai khảo sát có thể nói ngược nhau.
- So lượt hiển thị, CTR, vị trí qua ngày 27/04/2026: dữ liệu trước đó sai.
- "10.000 khách tin dùng", 4,9 sao, logo đối tác để "giữ chỗ" rồi lên bản thật. Bỏ câu đó đi thì "hàng nghìn khách" cũng phải bỏ theo.
- "Uy tín nhất", "số 1", "dẫn đầu", và cả "No.1", "best" trong title: ở Việt Nam cần tài liệu chứng minh **còn hạn**, ghi ngay trong quảng cáo.
- Bài có giọng thật bị viết lại cho mượt, mất từ và lập luận của chủ quán.
- Đổi ngày cập nhật hay gắn năm mới mà nội dung y nguyên.

## Kiểm trước khi báo xong

- [ ] `soi_trang.py` chạy lại trên HTML của bản đã đăng, không chỉ bản trên máy.
- [ ] Mỗi con số, lời khen, tên khách trên trang chỉ được tới nguồn.
- [ ] Số trong JSON-LD trùng số người đọc thấy.
- [ ] Trang mới có ít nhất ba liên kết nội bộ trỏ tới và nằm trong sitemap.
- [ ] Màn hình đầu trên điện thoại có lời hứa, một bằng chứng, một hành động.
- [ ] Kết quả đo AI ghi hệ, ngày, số lần chạy; không có điểm tự chế.
- [ ] Không hứa hạng, không hứa được AI nhắc.

## Cần người quyết

Câu khẳng định về sức khỏe, tài chính, "nhất"; dùng tên, ảnh, lời của khách; cho hay chặn bot huấn luyện, rút khỏi phần AI của Google; gộp, xóa trang hoặc đổi địa chỉ hàng loạt; tiêu tiền quảng cáo, trả người có ảnh hưởng; bấm đăng, gửi hàng loạt, trả lời công khai một đánh giá xấu.

## Giao lại

Một trang: lý do kèm bằng chứng, việc đã sửa (trước, sau), danh sách `[CẦN: …]`, việc chưa kiểm được, ngày đọc kết quả. Kèm bản đầy đủ để dán, bảng khẳng định và nguồn, và bộ câu hỏi đo AI nếu có làm.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
