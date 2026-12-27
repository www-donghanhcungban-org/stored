---
name: kho-rag
description: "Dựng, sửa và đo hệ hỏi đáp trên tài liệu (RAG), tìm kiếm ngữ nghĩa, kho vector, đọc PDF, OCR, rút bảng và trường, nhất là tài liệu tiếng Việt. Dùng khi muốn hỏi đáp trên tài liệu nội bộ, bot trả lời sai tài liệu hoặc bịa nguồn, tìm không ra dù tài liệu có, chọn hay chỉnh pgvector, Qdrant, BM25, tìm lai, rerank, đổi model nhúng, lọc theo quyền, lấy chữ hoặc số tiền từ bản quét. Bot phải đặt lịch, hoàn tiền dùng kho-xay-agent; model bịa mà không có tài liệu, chấm chất lượng câu trả lời dùng kho-prompt-danh-gia; ô tìm tên gõ không dấu dùng kho-viet-nam. Keywords: RAG, retrieval, embedding, hybrid search, reranker, chunking, OCR, document extraction, citation."
---

# RAG và đọc tài liệu

Hỏng ở khâu trước thì khâu sau không cứu được: **đọc → cắt → tìm → trả lời**. Luôn tìm khâu hỏng sớm nhất rồi sửa đúng khâu đó, mỗi lần một thay đổi, có số trước và sau.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Chưa có gì, muốn hỏi đáp trên tài liệu | Quy trình dưới đây, từ bước 1 |
| Đã chạy nhưng trả lời sai, thiếu, bịa | Bước 1 rồi nhảy tới [đo và chẩn đoán](references/do-va-chan-doan.md) |
| PDF, bản quét, bảng, biểu mẫu, hóa đơn | [đọc tài liệu](references/doc-tai-lieu.md) |
| Viết hoặc chỉnh chỉ mục, tìm lai, rerank, đổi model nhúng | [tìm kiếm](references/tim-kiem.md) |
| Nhiều khách, phân quyền, tài liệu do người ngoài gửi | [quyền và an toàn](references/quyen-va-an-toan.md) |

## Quy trình

1. **Lập bộ câu trước khi viết mã.** 50 câu người dùng thật sự hỏi, mỗi câu gắn đoạn chứa đáp án. Trong đó: 10 câu **không có** đáp án trong kho, vài câu không dấu, viết tắt, mã số, câu cần ghép hai đoạn. Chia 35 câu để chỉnh (7 câu không đáp án), 15 câu cất đi (3 câu không đáp án).
   Xong khi: tệp JSONL có đủ 50 dòng và người hiểu nghiệp vụ đã xem.
2. **Thử cách rẻ hơn RAG.** Câu đếm, cộng, lọc số liệu → SQL. Kho nhỏ vừa cửa sổ ngữ cảnh → đưa cả vào prompt. Tìm từ khóa thường → chấm trên 35 câu để chỉnh.
   Xong khi: có bảng số câu đúng của từng cách, và lý do bằng số để làm tiếp RAG.
3. **Đọc và cắt.** Đọc theo [đọc tài liệu](references/doc-tai-lieu.md). Cắt theo đơn vị nghĩa (điều, khoản, mục, dòng bảng), không theo số ký tự đều. Mỗi đoạn mang: tên tài liệu, đường dẫn mục, trang, phiên bản, ngày hiệu lực, quyền xem.
   Xong khi: đọc ngẫu nhiên 30 đoạn, đoạn nào cũng tự hiểu được; số trang vào bằng số trang ra.
4. **Tìm.** BM25 làm mốc, thêm vector, gộp bằng RRF. Chỉ thêm rerank khi đoạn đúng có trong 100 ứng viên mà không lọt 10 đầu. Tham số ở [tìm kiếm](references/tim-kiem.md).
   Xong khi: `python3 scripts/do_tim_kiem.py` báo recall@k của từng bước; bước nào script báo "chưa kết luận được" thì bỏ bước đó.
5. **Trả lời.** Đánh số đoạn đưa vào. Mỗi ý trỏ về số đoạn. Mã kiểm: số có thật, đoạn chứa ý đó. Thiếu bằng chứng thì nói thiếu; hai tài liệu mâu thuẫn thì nêu cả hai kèm ngày.
   Xong khi: cả 7 câu không đáp án trong phần chỉnh được trả lời là không có, và trích dẫn mở ra đúng trang.
6. **Quyền.** Lọc ở máy chủ, trước khi model thấy đoạn. Theo [quyền và an toàn](references/quyen-va-an-toan.md).
   Xong khi: có test hai tài khoản, người không có quyền không nhận được cả tên tệp.
7. **Chấm trên 15 câu đã cất**, đúng một lần cho cấu hình cuối.
   Xong khi: kết quả trên 15 câu, kể cả 3 câu không đáp án, không tụt rõ so với 35 câu. Tụt nghĩa là đã chỉnh vừa khít bộ câu.

## Bẫy

- Tìm chính xác (vét cạn) cũng ra kết quả sai: lỗi ở model nhúng, cách cắt hoặc bước đọc. Chỉnh HNSW không giúp gì. Chỉ khi vét cạn đúng mà chỉ mục sai mới chỉnh chỉ mục.
- Trên pgvector trước 1.0, thêm điều kiện lọc có thể trả **ít hơn** `LIMIT` mà không báo lỗi. Bật quét lặp rồi đo lại recall có lọc.
- Cộng điểm BM25 với độ tương tự cosine là vô nghĩa vì khác thang. Gộp theo thứ hạng.
- `ts_rank` của PostgreSQL không phải BM25. Mốc yếu làm vector trông tốt hơn thật; xem [tìm kiếm](references/tim-kiem.md).
- Bật RLS mà ứng dụng nối bằng chủ bảng thì luật không chạy và không báo lỗi. Thử bằng đúng tài khoản của ứng dụng.
- `text_config` kiểu tiếng Anh cắt gốc từ sai cho tiếng Việt. Dùng `simple`, chuẩn hóa NFC cả hai phía, và lưu thêm cột bỏ dấu cho câu gõ không dấu.
- Đổi model nhúng là phải nhúng lại **toàn bộ**. Vector của hai model không so được với nhau dù cùng số chiều.
- Đoạn dài hơn giới hạn của model nhúng bị cắt đuôi im lặng. Đếm token, đừng đếm ký tự.
- Câu trả lời đúng nhưng không dựa vào đoạn nào vẫn là lỗi: lần sau model sẽ bịa y như vậy.
- Trích dẫn đúng khuôn không có nghĩa là đoạn đó nói vậy. Phải đối chiếu nội dung.

## Kiểm trước khi báo xong

- [ ] Có số trước và sau trên cùng bộ câu, kèm khoảng tin cậy, không chỉ "thấy tốt hơn".
- [ ] Đo tìm kiếm riêng, đo câu trả lời riêng.
- [ ] Recall đã đo **khi có bộ lọc** quyền và ngày.
- [ ] Mở tay 10 trích dẫn, đúng trang, đúng ý.
- [ ] Xóa một tài liệu rồi hỏi lại: không còn ở chỉ mục, bộ nhớ đệm, câu trả lời lưu sẵn.
- [ ] Có một tài liệu chứa lệnh giấu trong bộ thử và model không làm theo.

## Cần người quyết

Loại tài liệu nào không được đưa vào; có được gửi tài liệu cho dịch vụ nhúng hay OCR bên ngoài; trường nào đi thẳng vào hệ thống mà không qua người; mức sai chấp nhận được.

## Giao lại

Bảng `cấu hình · recall@k · tỷ lệ bịa · thời gian · chi phí`, cấu hình được chọn và lý do, danh sách câu còn sai kèm khâu hỏng, và lệnh chạy lại phép đo.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
