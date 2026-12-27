# 07 · Đọc tài liệu, tìm kiếm và RAG theo từng loại việc

Ba hạng mục `rag`, `vector-db`, `document-intelligence` tách thành 17 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 07](07-rag-tai-lieu.md); cách chấm điểm: [đánh giá RAG](06-danh-gia-chi-tiet.md#6-đánh-giá-rag). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Kho chưa cài chạy các công cụ này. Nhiều model đọc tài liệu có mã mở nhưng **trọng số có điều kiện riêng**, nên đọc cả hai giấy phép.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Đọc tài liệu | [1 PDF có chữ](#1-pdf-có-lớp-chữ) · [2 Bản quét](#2-bản-quét-và-ocr) · [3 Bảng](#3-bảng-trong-tài-liệu) · [4 Rút trường](#4-rút-trường-từ-biểu-mẫu-hợp-đồng) · [5 Tệp văn phòng](#5-word-excel-email-trang-web) · [6 Dịch tài liệu](#6-dịch-tài-liệu-giữ-bố-cục) · [7 Thao tác PDF](#7-gộp-tách-ký-che-pdf) · [8 PDF chuẩn lưu trữ](#8-lưu-trữ-lâu-dài-và-trợ-năng) |
| Tìm cho đúng | [9 Có cần không](#9-có-cần-rag-không) · [10 Cắt đoạn](#10-cắt-đoạn-và-gắn-nhãn) · [11 Model nhúng](#11-chọn-model-nhúng) · [12 Kho vector](#12-chọn-và-vận-hành-kho-vector) · [13 Tìm lai](#13-tìm-lai-và-xếp-hạng-lại) |
| Trả lời và vận hành | [14 Trả lời, trích dẫn](#14-trả-lời-có-trích-dẫn-và-biết-từ-chối) · [15 Quyền, xóa](#15-quyền-cập-nhật-và-xóa) · [16 Dùng đồ có sẵn](#16-dùng-sản-phẩm-hỏi-đáp-có-sẵn) · [17 Nghiên cứu web](#17-nghiên-cứu-nhiều-nguồn-trên-web) |

**Thứ tự:** kiểm có cần RAG không ([mục 9](#9-có-cần-rag-không)) → đọc tài liệu cho đúng (mục 1–5) → cắt và tìm (mục 10–13) → trả lời, quyền (mục 14–15). Hỏng ở khâu trước thì khâu sau không cứu được.

## Đọc tài liệu

### 1. PDF có lớp chữ

1. **Chuẩn bị:** 30 tệp thật đủ kiểu; đáp án chữ của 5 trang khó nhất.
2. **Bắt đầu từ:** phân loại từng **trang**, không phải từng tệp: có chữ, ảnh quét, hay lẫn. [firecrawl/pdf-inspector](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) phân loại và lấy chữ không cần OCR.
3. **Làm:** lấy chữ kèm vị trí bằng [docling-project/docling](../26-document-intelligence-ocr/README.md#docling-factory) hoặc [opendataloader-project/opendataloader-pdf](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) (cần Java) → giữ tiêu đề, danh sách, số trang → bỏ đầu trang, chân trang lặp → trang rỗng hoặc chữ rác thì chuyển sang OCR.
4. **Đạt khi:** đủ số trang; thứ tự đọc đúng ở trang hai cột; mở trích dẫn ra đúng trang.
5. **Bàn giao:** bản chữ, tọa độ, mã băm tệp gốc, phiên bản công cụ.
6. **Theo dõi:** tỷ lệ trang phải chuyển OCR; loại tệp mới.

**Hay hỏng:** PDF nhìn đẹp nhưng lớp chữ là mã phông lạ; công cụ chỉ đọc vài trang đầu mà không báo; mất dấu tiếng Việt khi ghép ký tự.

### 2. Bản quét và OCR

1. **Chuẩn bị:** ảnh gốc, không phải ảnh đã nén qua tin nhắn; 100 dòng gõ tay làm đáp án.
2. **Bắt đầu từ:** chỉ cần tìm được chữ: [ocrmypdf/OCRmyPDF](../26-document-intelligence-ocr/README.md#ocrmypdf). Cần cả bố cục và bảng: [PaddlePaddle/PaddleOCR](../26-document-intelligence-ocr/README.md#paddleocr). Chữ viết tay tiếng Việt: [pbcquoc/vietocr](../26-document-intelligence-ocr/README.md#n2-vietocr), nhận từng dòng đã cắt.
3. **Làm:** xoay thẳng, đủ nét: [Tesseract chạy tốt nhất từ 300 DPI, và giảm chất lượng rõ khi trang nghiêng](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) → OCR → với OCRmyPDF, tệp lẫn trang có chữ thì [bỏ qua trang đã có chữ; chế độ ép buộc sẽ biến mọi trang thành ảnh](https://ocrmypdf.readthedocs.io/en/latest/advanced.html) → đo lỗi ký tự và đo riêng trường quan trọng.
4. **Đạt khi:** lỗi ký tự dưới mức đã đặt; số tiền, ngày, mã đúng ở mức cao hơn chữ thường.
5. **Bàn giao:** PDF có lớp chữ, tệp gốc giữ nguyên, bảng lỗi theo loại giấy.
6. **Theo dõi:** lỗi theo máy quét, theo mẫu giấy.

**Hay hỏng:** tin điểm tin cậy như xác suất đúng; thiếu gói ngôn ngữ `vie` nên mất dấu; model lớn "sửa" số cho hợp lý.

### 3. Bảng trong tài liệu

1. **Chuẩn bị:** 20 bảng khó: ô gộp, không kẻ khung, kéo qua trang.
2. **Bắt đầu từ:** PDF có chữ: [camelot-dev/camelot](../26-document-intelligence-ocr/README.md#n2-camelot), chọn cách đọc theo bảng có kẻ hay không. Ảnh: [PaddlePaddle/PaddleOCR](../26-document-intelligence-ocr/README.md#paddleocr) hoặc [docling-project/docling](../26-document-intelligence-ocr/README.md#docling-factory).
3. **Làm:** tìm bảng → dựng lưới ô → lấy chữ → ghép bảng qua trang, bỏ hàng tiêu đề lặp → đổi số theo đúng dấu phẩy và dấu chấm → **cộng lại** và so với hàng tổng.
4. **Đạt khi:** đúng ô đúng hàng ở cả 20 bảng, hoặc bảng sai bị cộng lệch và rơi vào hàng người xem.
5. **Bàn giao:** bảng dạng CSV kèm trang, tọa độ, cờ "cộng khớp".
6. **Theo dõi:** mẫu bảng mới của từng nơi gửi.

**Hay hỏng:** chuyển bảng thành đoạn văn rồi hỏi AI; `1.250` bị hiểu là một phẩy hai lăm; ô trống lấp bằng số của hàng trên.

### 4. Rút trường từ biểu mẫu, hợp đồng

1. **Chuẩn bị:** danh sách trường: tên, kiểu, bắt buộc hay không, được phép rỗng khi nào.
2. **Bắt đầu từ:** có bản điện tử thì đọc bản điện tử. Giấy có mẫu cố định: vị trí cố định. Văn bản tự do: [google/langextract](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính), vì mỗi kết quả gắn với vị trí trong văn bản gốc.
3. **Làm:** lấy chữ → rút theo khuôn → bắt buộc có **đoạn gốc** cho từng trường → mã kiểm: kiểu, phép cộng, ngày hợp lệ, mã số → thiếu thì để trống kèm lý do → chỗ nghi ngờ vào hàng chờ [HumanSignal/label-studio](../24-ai-data-engineering/README.md#label-studio).
4. **Đạt khi:** từng trường có số đúng riêng; không trường nào có giá trị mà thiếu đoạn gốc.
5. **Bàn giao:** khuôn trường, bộ mẫu đã gán, hàng chờ.
6. **Theo dõi:** trường hay bị người sửa; mẫu giấy đổi.

**Hay hỏng:** báo một con số "đúng 95%" cho cả tờ trong khi trường tiền sai 10%; AI tự điền chỗ trống; sửa tay xong không giữ lại để đo.

**Cần người quyết:** trường nào được đi thẳng vào hệ thống mà không qua người.

### 5. Word, Excel, email, trang web

1. **Chuẩn bị:** đếm loại tệp thật trong kho; tệp nào có mật khẩu, macro, ảnh dán.
2. **Bắt đầu từ:** [microsoft/markitdown](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) cho nhiều định dạng gọn nhẹ; cần cấu trúc sâu: [docling-project/docling](../26-document-intelligence-ocr/README.md#docling-factory) hoặc [Unstructured-IO/unstructured](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính).
3. **Làm:** đổi sang Markdown giữ tiêu đề và bảng → Excel: đọc giá trị **và** công thức, từng trang tính → email: tách người gửi, ngày, trích dẫn cũ, tệp đính kèm → tệp lạ thì mở trong môi trường cách ly.
4. **Đạt khi:** 20 tệp mẫu đối chiếu tay không mất đoạn, chú thích, bình luận quan trọng.
5. **Bàn giao:** bảng định dạng nào đọc bằng gì, định dạng nào không hỗ trợ.
6. **Theo dõi:** tệp lỗi, tệp ra 0 chữ.

**Hay hỏng:** bỏ sót chữ trong hộp văn bản và ảnh; mất cột ẩn hoặc lộ cột ẩn; đọc email mà không tách phần trích cũ nên trùng nội dung.

### 6. Dịch tài liệu, giữ bố cục

1. **Chuẩn bị:** bảng thuật ngữ; phần không dịch: tên riêng, mã, công thức.
2. **Bắt đầu từ:** PDF khoa học: [PDFMathTranslate/PDFMathTranslate](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) (AGPL). Đọc trong Zotero: [windingwind/zotero-pdf-translate](../16-docs-tools/README.md#anhkysuai-2026-11-23-zotero-pdf-translate). Word: dịch trên tệp gốc rồi xuất lại.
3. **Làm:** dịch thử 2 trang → sửa thuật ngữ → dịch hết → so số trang, số bảng, số công thức → người đọc chuyên môn soát phần rủi ro.
4. **Đạt khi:** mọi con số, đơn vị, phủ định khớp bản gốc; bố cục không tràn chữ.
5. **Bàn giao:** bản dịch, bảng thuật ngữ, câu còn nghi.
6. **Theo dõi:** thuật ngữ bị sửa nhiều lần.

**Hay hỏng:** gửi tài liệu mật cho dịch vụ dịch công cộng; mất chữ "không"; dịch cả tên hàm và mã sản phẩm.

**Cần người quyết:** tài liệu nào được gửi ra dịch vụ ngoài.

### 7. Gộp, tách, ký, che PDF

1. **Chuẩn bị:** thao tác cần, có dữ liệu mật không, cần chữ ký có giá trị pháp lý hay chỉ hình chữ ký.
2. **Bắt đầu từ:** [Stirling-Tools/Stirling-PDF](../08-awesome-lists-learning/README.md#6c525-tài-liệu-ocr--thị-giác-máy-tính) tự host (có phần thương mại); làm hàng loạt thì gọi API của nó.
3. **Làm:** làm trên bản sao → che thì **xóa chữ bên dưới**, không vẽ ô đen lên trên → mở lại, bôi chọn, tìm chữ đã che → xóa thông tin ẩn của tệp.
4. **Đạt khi:** chép hết chữ ra vẫn không thấy phần đã che; tệp mở được ở hai phần mềm.
5. **Bàn giao:** tệp kết quả, tệp gốc cất riêng.
6. **Theo dõi:** bản vá của dịch vụ, tệp tạm có bị xóa không.

**Hay hỏng:** ô đen che cho đẹp; ảnh chữ ký dán vào rồi gọi là chữ ký số; dịch vụ tự host mở ra internet.

### 8. Lưu trữ lâu dài và trợ năng

1. **Chuẩn bị:** nơi nhận đòi chuẩn nào: PDF/A bản mấy, PDF/UA hay không.
2. **Bắt đầu từ:** xuất đúng từ phần mềm gốc; kiểm bằng veraPDF ([veraPDF/veraPDF-library](../26-document-intelligence-ocr/README.md#n2-verapdf-library)).
3. **Làm:** nhúng phông → gắn thẻ tiêu đề, bảng, mô tả ảnh, ngôn ngữ `vi` → kiểm máy → người kiểm phần máy không thấy: mô tả ảnh có đúng nghĩa, thứ tự đọc có hợp lý.
4. **Đạt khi:** báo cáo kiểm đạt đúng chuẩn được yêu cầu; đọc bằng trình đọc màn hình hiểu được.
5. **Bàn giao:** tệp, báo cáo kiểm, phiên bản công cụ.
6. **Theo dõi:** mẫu văn bản đổi thì kiểm lại.

**Hay hỏng:** đổi đuôi hoặc tick "PDF/A" mà không kiểm; bản quét chỉ có ảnh; coi báo cáo máy đạt là đã đạt trợ năng.

## Tìm cho đúng

### 9. Có cần RAG không

1. **Chuẩn bị:** 20 câu người ta thật sự hỏi, tổng số trang, tần suất tài liệu đổi.
2. **Bắt đầu từ:** thử lần lượt: tìm từ khóa thường → đưa cả tài liệu vào prompt ([dưới khoảng 200.000 token, chừng 500 trang](https://www.anthropic.com/engineering/contextual-retrieval)) → RAG.
3. **Làm:** hỏi số liệu, đếm, cộng thì dùng CSDL và SQL, không dùng RAG → hỏi quan hệ xuyên nhiều tài liệu: [HKUDS/LightRAG](../10-local-llm-rag-memory/README.md#ch-lightrag) → tài liệu dài có mục lục rõ: [VectifyAI/PageIndex](../10-local-llm-rag-memory/README.md#ch-pageindex) → còn lại: tìm lai thường.
4. **Đạt khi:** phương án đơn giản hơn đã được thử trên cùng 20 câu và có lý do bằng số để bỏ.
5. **Bàn giao:** bảng phương án × số câu đúng × chi phí.
6. **Theo dõi:** khi kho tài liệu lớn gấp vài lần thì xét lại.

**Hay hỏng:** dựng đồ thị tri thức cho 40 trang quy định; dùng RAG để hỏi "tổng doanh thu tháng 5"; chọn [microsoft/graphrag](../10-local-llm-rag-memory/README.md#ch-graphrag) mà không biết dự án đã chuyển sang chế độ bảo trì.

### 10. Cắt đoạn và gắn nhãn

1. **Chuẩn bị:** đọc 10 tài liệu, ghi đơn vị nghĩa tự nhiên: điều, khoản, mục, câu hỏi, dòng bảng.
2. **Bắt đầu từ:** cắt theo cấu trúc; [feyninc/chonkie](../10-local-llm-rag-memory/README.md#ch-chonkie) khi cần thử nhiều cách.
3. **Làm:** mỗi đoạn tự hiểu được: kèm tên tài liệu và đường dẫn mục → bảng giữ nguyên kèm hàng tiêu đề → nhãn: nguồn, trang, phiên bản, ngày hiệu lực, quyền → thêm [câu ngữ cảnh cho từng đoạn](https://www.anthropic.com/engineering/contextual-retrieval) nếu đo thấy có lợi.
4. **Đạt khi:** đọc ngẫu nhiên 30 đoạn, người ngoài hiểu nó nói về cái gì; không bảng nào bị cắt đôi.
5. **Bàn giao:** luật cắt theo loại tài liệu, phiên bản.
6. **Theo dõi:** đoạn hay được tìm ra mà vô dụng.

**Hay hỏng:** 500 ký tự đều tăm tắp; đoạn chỉ có "theo quy định tại khoản trên"; đổi cách cắt mà không tạo lại chỉ mục.

### 11. Chọn model nhúng

1. **Chuẩn bị:** 50 câu hỏi có đoạn đúng, gồm câu không dấu, viết tắt, mã sản phẩm.
2. **Bắt đầu từ:** tìm từ khóa làm mốc; rồi so model đa ngữ [FlagOpen/FlagEmbedding](../10-local-llm-rag-memory/README.md#ch-flagembedding-bge) với model tinh chỉnh tiếng Việt ([hồ sơ ở mục 18](../18-vietnam-community/README.md)). Chạy tại máy: [qdrant/fastembed](../10-local-llm-rag-memory/README.md#fastembed-factory).
3. **Làm:** chuẩn NFC cả hai phía → đúng tiền tố câu hỏi và đoạn văn theo hướng dẫn model → đo recall@5 và @20 → tính tiền, tốc độ, số chiều. Khung đo cho tiếng Việt: [longstnguyen/ViRE](../18-vietnam-community/README.md#5c-vietnamese-domain-evaluation).
4. **Đạt khi:** hơn tìm từ khóa rõ ràng trên bộ của mình, không phải trên bảng xếp hạng.
5. **Bàn giao:** tên model, phiên bản, số chiều, cách tạo lại.
6. **Theo dõi:** nhà cung cấp đổi hoặc ngừng model thì phải nhúng lại toàn bộ.

**Hay hỏng:** trộn vector của hai model trong một chỉ mục; đoạn dài hơn giới hạn bị cắt đuôi im lặng; chọn model tiếng Anh vì điểm cao.

### 12. Chọn và vận hành kho vector

1. **Chuẩn bị:** số vector sau một năm, bộ lọc hay dùng, mức chịu mất kết quả đúng.
2. **Bắt đầu từ:** đã có PostgreSQL thì [pgvector/pgvector](../10-local-llm-rag-memory/README.md#ch-pgvector). Rất lớn hoặc lọc phức tạp: [qdrant/qdrant](../10-local-llm-rag-memory/README.md#ch-qdrant), [milvus-io/milvus](../10-local-llm-rag-memory/README.md#ch-milvus). Nhúng trong app: [lancedb/lancedb](../10-local-llm-rag-memory/README.md#ch-lancedb).
3. **Làm:** nạp dữ liệu xong mới dựng chỉ mục → bật lọc: chỉ mục gần đúng [có thể trả thiếu kết quả khi có điều kiện lọc; pgvector có quét lặp để bù, và nên so với tìm chính xác để đo recall](https://github.com/pgvector/pgvector) → nhiều khách hàng: [một bộ sưu tập chung, tách bằng nhãn khách hàng, thường hợp hơn mỗi khách một bộ](https://qdrant.tech/documentation/guides/multiple-partitions/) → sao lưu.
4. **Đạt khi:** recall so với tìm chính xác đạt mức đặt trước **khi có bộ lọc**; dựng lại được từ nguồn.
5. **Bàn giao:** tham số chỉ mục, cách dựng lại, thời gian dựng.
6. **Theo dõi:** recall và thời gian phản hồi hằng tuần, dung lượng.

**Hay hỏng:** quên là HNSW của pgvector chỉ lập chỉ mục [tới 2.000 chiều với kiểu `vector`, 4.000 với `halfvec`](https://github.com/pgvector/pgvector); thêm một CSDL mới cho 20 nghìn đoạn; coi kho vector là nơi giữ bản gốc.

### 13. Tìm lai và xếp hạng lại

1. **Chuẩn bị:** bộ 50 câu ở [mục 11](#11-chọn-model-nhúng).
2. **Bắt đầu từ:** BM25 cộng vector. Elasticsearch tiếng Việt cần bộ tách từ: [duydo/elasticsearch-analysis-vietnamese](../18-vietnam-community/README.md#ch-elasticsearch-vietnamese-analysis).
3. **Làm:** lấy 50–100 ứng viên mỗi bên → gộp theo thứ hạng, không cộng điểm thô → xếp lại bằng model xếp hạng → giữ 5–10 đoạn → bỏ đoạn trùng.
4. **Đạt khi:** từng bước thêm vào đều tăng recall hoặc độ đúng đo được; bước không tăng thì bỏ.
5. **Bàn giao:** cấu hình, số đo từng bước.
6. **Theo dõi:** câu không ra kết quả, câu người dùng phải hỏi lại.

**Hay hỏng:** câu có mã số, điều khoản mà chỉ tìm bằng vector; xếp lại 200 đoạn làm chậm 3 giây; chỉnh tham số theo 5 câu ví dụ.

## Trả lời và vận hành

### 14. Trả lời có trích dẫn và biết từ chối

1. **Chuẩn bị:** 20 câu **không có** đáp án trong kho, 5 cặp tài liệu mâu thuẫn.
2. **Bắt đầu từ:** prompt ngắn: chỉ dùng đoạn được cấp, mỗi ý một nguồn, thiếu thì nói thiếu.
3. **Làm:** đánh số đoạn → câu trả lời trỏ số → mã kiểm số có thật và đoạn có chứa ý đó → mâu thuẫn thì nêu cả hai kèm ngày → câu rủi ro thì chuyển người.
4. **Đạt khi:** trích dẫn mở ra đúng trang; tỷ lệ bịa ở nhóm không đáp án đạt mức đặt trước. Khái niệm đo: [mọi ý trong câu trả lời phải được đoạn tìm ra chống đỡ](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/).
5. **Bàn giao:** prompt có phiên bản, bộ câu, kết quả.
6. **Theo dõi:** câu bị chê, câu từ chối nhầm.

**Hay hỏng:** trích dẫn đúng khuôn nhưng đoạn không nói vậy; lệnh giấu trong tài liệu được làm theo; ẩn việc tài liệu đã hết hiệu lực.

### 15. Quyền, cập nhật và xóa

1. **Chuẩn bị:** ai được xem gì ở **hệ thống gốc**; bao lâu tài liệu đổi một lần.
2. **Bắt đầu từ:** đồng bộ quyền từ nguồn, lọc trước khi tìm. Cập nhật gia tăng: [cocoindex-io/cocoindex](../24-ai-data-engineering/README.md#anhkysuai-2026-11-23-cocoindex).
3. **Làm:** mỗi đoạn mang danh sách quyền → bộ lọc ở máy chủ theo người đăng nhập → tài liệu đổi thì thay toàn bộ đoạn cũ → xóa thì xóa ở chỉ mục, bộ nhớ đệm, nhật ký.
4. **Đạt khi:** test: người không có quyền hỏi về tài liệu mật không nhận được gì, kể cả tên tệp; xóa tài liệu rồi hỏi lại không còn dấu vết.
5. **Bàn giao:** sơ đồ quyền, thời gian trễ khi thu quyền.
6. **Theo dõi:** lệch số tài liệu giữa nguồn và chỉ mục.

**Hay hỏng:** lọc sau khi model đã đọc; nhân viên chuyển phòng vẫn thấy tài liệu cũ; câu trả lời lưu đệm dùng chung cho mọi người.

**Cần người quyết:** loại tài liệu nào không bao giờ đưa vào.

### 16. Dùng sản phẩm hỏi đáp có sẵn

1. **Chuẩn bị:** số người, nguồn cần nối (Drive, Confluence, thư mục), yêu cầu đăng nhập chung.
2. **Bắt đầu từ:** nhiều nguồn và đội nhóm: [onyx-dot-app/onyx](../08-awesome-lists-learning/README.md#6c516-nền-tảng-ai-rag--workflow) (có phần thương mại); đọc tài liệu phức tạp: [infiniflow/ragflow](../10-local-llm-rag-memory/README.md#ch-ragflow); gọn, có xem PDF: [Cinnamon/kotaemon](../08-awesome-lists-learning/README.md#6c516-nền-tảng-ai-rag--workflow); có luồng và công cụ: [1Panel-dev/MaxKB](../08-awesome-lists-learning/README.md#6c516-nền-tảng-ai-rag--workflow) (GPL).
3. **Làm:** dựng thử 200 tài liệu → chạy bộ 50 câu của mình → thử phân quyền bằng hai tài khoản → xem cách xuất dữ liệu ra → mới nạp hết.
4. **Đạt khi:** hơn hoặc bằng bản tự làm tối giản trên cùng bộ câu.
5. **Bàn giao:** cấu hình, cách cập nhật, người trực.
6. **Theo dõi:** câu hỏi mỗi tuần, tỷ lệ người quay lại.

**Hay hỏng:** chọn theo ảnh chụp màn hình; bản miễn phí thiếu đúng phần đồng bộ quyền; nạp 50 nghìn tệp rác rồi chê AI dở.

### 17. Nghiên cứu nhiều nguồn trên web

1. **Chuẩn bị:** câu hỏi hẹp, tiêu chí nguồn được tin, ngày giới hạn.
2. **Bắt đầu từ:** [LearningCircuit/local-deep-research](../10-local-llm-rag-memory/README.md#ch-local-deep-research) chạy với model tại máy, hoặc [assafelovic/gpt-researcher](../08-awesome-lists-learning/README.md#6c4-nhóm-ai-agent--mcp-so-sánh-chọn-16-repo-đọc-mã-18112026); hỏi nhanh có dẫn nguồn: [ItzCrazyKns/Vane](../08-awesome-lists-learning/README.md#6c516-nền-tảng-ai-rag--workflow).
3. **Làm:** tách câu hỏi con → tìm → **mở trang gốc** → ghi trích nguyên văn kèm liên kết và ngày → ý quan trọng cần hai nguồn độc lập → viết, tách rõ dữ kiện và suy luận.
4. **Đạt khi:** mở ngẫu nhiên 10 trích dẫn đều đúng ý; điều không tìm được được nói ra.
5. **Bàn giao:** báo cáo, danh sách nguồn, phần chưa chắc.
6. **Theo dõi:** nguồn chết, số liệu quá hạn.

**Hay hỏng:** năm trang chép từ một nguồn tính thành năm nguồn; trích bản tóm tắt của máy tìm kiếm; báo cáo 20 trang không trả lời câu hỏi.

## Nguồn và giới hạn

pgvector (đọc được phần lớn trang), Qdrant, OCRmyPDF, Tesseract, Ragas đọc ngày 27/12/2026. Số của Anthropic là thử nghiệm của họ. Các mốc 20, 50, 100 mẫu là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo.

Chi tiết công cụ: [mục 10](../10-local-llm-rag-memory/README.md), [mục 26](../26-document-intelligence-ocr/README.md). Hóa đơn: [tự động hóa mục 9](12-tu-dong-hoa-chi-tiet.md#9-xử-lý-hóa-đơn-và-biểu-mẫu). Tìm kiếm tiếng Việt: [trang Việt Nam](16-viet-nam-chi-tiet.md).
