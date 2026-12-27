# 07 · RAG, OCR và xử lý tài liệu

**Đích:** câu trả lời đúng, chỉ được tới trang gốc, tôn trọng quyền xem, và nói "không tìm thấy" khi tài liệu không có.

Gồm các hạng mục: `rag`, `vector-db`, `document-intelligence`.

> Làm một việc cụ thể: xem [hỏi đáp trên tài liệu theo 17 loại việc](07-rag-chi-tiet.md) (cắt đoạn, tìm lai, quyền, đọc bản scan, bảng).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Tìm đúng đoạn | Recall@k báo riêng, trước khi xét câu trả lời | Bộ câu hỏi có gắn đoạn đúng | Ngưỡng tự đặt; đo như [Anthropic](https://www.anthropic.com/engineering/contextual-retrieval) (1 − recall@20) |
| Câu trả lời có căn cứ | Mỗi ý trỏ tới tài liệu, trang; trích dẫn mở ra đúng chỗ | Kiểm máy trích dẫn, người đọc mẫu | Đề xuất |
| Biết từ chối | Có nhóm câu hỏi không có đáp án trong kho tài liệu | Đếm tỷ lệ bịa | Đề xuất |
| Quyền | Người A không bao giờ nhận đoạn chỉ B được xem | Lọc quyền **trước** khi xếp hạng, test chéo tài khoản | [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| OCR | Đo lỗi ký tự, và đo riêng **trường quan trọng**: số tiền, ngày, mã | So với bản nhập tay | Đề xuất |
| Bảng | Đúng ô, đúng hàng, tổng khớp | Cộng lại, đối chiếu | Đề xuất |

## Làm theo thứ tự

1. **Kiểm xem có cần RAG không.** Tài liệu dưới khoảng 200.000 token (chừng 500 trang) thì [có thể đưa thẳng cả vào prompt](https://www.anthropic.com/engineering/contextual-retrieval).
2. **Phân loại đầu vào.** PDF có chữ thì lấy chữ trực tiếp, chỉ OCR trang scan. Tách bảng, biểu mẫu, chữ viết tay thành đường riêng.
3. **Gom 50–100 câu hỏi thật** kèm đoạn đúng (đề xuất), gồm câu không có đáp án, câu hỏi bằng mã số, câu viết không dấu.
4. **Cắt theo cấu trúc:** điều, khoản, mục, bảng nguyên vẹn. Mỗi đoạn mang tên tài liệu, mục, trang, phiên bản, ngày hiệu lực và quyền.
5. **Tìm lai:** từ khóa (BM25) cộng vector, rồi xếp hạng lại. Trong thử nghiệm của Anthropic, tỷ lệ tìm trượt giảm từ 5,7% xuống 3,7% khi thêm ngữ cảnh cho đoạn, 2,9% khi thêm BM25, và 1,9% khi thêm xếp hạng lại. Dữ liệu của bạn sẽ khác, phải đo lại.
6. **Trả lời có kỷ luật:** chỉ dùng đoạn được cấp, trích dẫn từng ý, thiếu thì nói thiếu, hai tài liệu mâu thuẫn thì nêu cả hai kèm ngày.
7. **Cập nhật và xóa.** Tài liệu bị thay thì đoạn cũ phải biến mất khỏi chỉ mục. Có test cho việc này.
8. **Trường quan trọng qua người.** Dưới ngưỡng tin cậy hoặc sai phép cộng thì vào hàng chờ duyệt.

### Riêng cho tiếng Việt

Chuẩn hóa NFC trước khi tạo chỉ mục **và** trước khi tìm ([UAX #15](https://www.unicode.org/reports/tr15/)). Đánh chỉ mục thêm bản không dấu. Thử model nhúng tiếng Việt và model đa ngữ trên cùng bộ câu hỏi, không chọn theo tên. Kiểm OCR với các dấu dễ lẫn: ổ/ỗ/ồ, ư/u, đ/d.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Đọc nhiều định dạng | [docling-project/docling](../26-document-intelligence-ocr/README.md#docling-factory) | Có trạng thái đọc một phần; phải xử lý, đừng bỏ qua |
| Thêm lớp chữ cho PDF scan | [ocrmypdf/OCRmyPDF](../26-document-intelligence-ocr/README.md#ocrmypdf) | |
| OCR có bảng, bố cục | [PaddlePaddle/PaddleOCR](../26-document-intelligence-ocr/README.md#paddleocr) | |
| Chữ Việt, chữ viết tay | [pbcquoc/vietocr](../26-document-intelligence-ocr/README.md#n2-vietocr) | |
| Bảng trong PDF có chữ | [camelot-dev/camelot](../26-document-intelligence-ocr/README.md#n2-camelot) | |
| Kho vector | [pgvector/pgvector](../10-local-llm-rag-memory/README.md#ch-pgvector) trước; [qdrant/qdrant](../10-local-llm-rag-memory/README.md#ch-qdrant) khi quy mô đòi hỏi | Ở chung Postgres thì quyền và xóa đơn giản hơn |
| Cập nhật gia tăng | [cocoindex-io/cocoindex](../24-ai-data-engineering/README.md#anhkysuai-2026-11-23-cocoindex) | |
| Đo tìm kiếm tiếng Việt | [longstnguyen/ViRE](../18-vietnam-community/README.md#5c-vietnamese-domain-evaluation) | |
| Hàng chờ duyệt | [HumanSignal/label-studio](../24-ai-data-engineering/README.md#label-studio) | |

## Sai hay gặp

- Chỉnh prompt cả tuần trong khi đoạn đúng chưa từng được tìm ra.
- Cắt đều mỗi 500 ký tự, xẻ đôi bảng và điều khoản.
- Lọc quyền sau khi model đã đọc.
- Tin điểm tin cậy của OCR như xác suất đúng.
- Lệnh giấu trong tài liệu được model làm theo.

## Câu giao việc

> Tài liệu ở `docs/`, 60 câu hỏi kèm đoạn đúng ở `eval/`. Bước 1: đo recall@5 và recall@20 với BM25, vector, và lai. Bước 2: chỉ khi khâu tìm đạt [ngưỡng], làm phần trả lời có trích dẫn trang. Báo riêng: đúng, sai, bịa, từ chối đúng, từ chối nhầm. Thêm test: người không có quyền hỏi về tài liệu mật thì không nhận được gì, kể cả tên tệp.

## Nguồn và giới hạn

Số liệu của Anthropic là thử nghiệm của họ trên tập dữ liệu của họ, đọc ngày 27/12/2026. Chi tiết: [mục 10](../10-local-llm-rag-memory/README.md), [mục 26](../26-document-intelligence-ocr/README.md), [PLAYBOOK §2](../PLAYBOOK.md#2-tài-liệu-dữ-liệu-văn-phòng--tự-động-hóa).
