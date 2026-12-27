# Viết và xử lý ngôn ngữ

Đọc khi viết, sửa, dịch tiếng Việt; khi tách từ, phân loại, chọn model.

## Viết không ra giọng dịch

Trước khi viết: người đọc là ai, xưng hô thế nào, bảng thuật ngữ của dự án. Giữ một khái niệm một từ.

| Thấy | Sửa |
|---|---|
| "được thực hiện bởi hệ thống" | "hệ thống làm…" |
| "một cách nhanh chóng" | "nhanh" |
| "sự thay đổi", "việc cập nhật" đứng đầu câu | dùng động từ: "đổi", "cập nhật" |
| "Có một vấn đề với…" | nói hỏng gì, làm gì tiếp |
| "Bạn có muốn…? Có / Không" | nút mang tên hành động: "Xóa đơn", "Giữ lại" |
| "các", "những" trước mọi danh từ | bỏ khi đã rõ số nhiều |
| "chăm sóc điều đó", "tại cuối ngày" | dịch ý, không dịch chữ |
| Viết Hoa Từng Từ trong tiêu đề | chỉ hoa chữ đầu và tên riêng |

- Thuật ngữ quen dùng (API, commit, cache) giữ nguyên; giải thích ở lần đầu nếu người đọc không làm kỹ thuật.
- Lỗi cho người dùng: điều gì xảy ra, dữ liệu có mất không, làm gì tiếp.
- Đọc to một lượt. Chỗ nào phải thở giữa câu thì tách câu.
- Số, tên, liên kết, đơn vị phải khớp bản gốc: so riêng một lượt, không gộp với lượt sửa văn.
- Vùng miền: chọn một giọng cho cả sản phẩm. Đừng trộn "nghìn" với "ngàn", "lợn" với "heo".
- Bố cục: chữ có hai tầng dấu cần giãn dòng rộng hơn và phông có đủ chữ Việt. Kiểm bằng "Ặ Ẫ Ở Ữ ỵ".

Khi biên tập bài người khác: sửa lỗi thì sửa, còn chỗ thuộc giọng thì đề xuất. Trả lại kèm danh sách chỗ đổi nghĩa.

## Xử lý ngôn ngữ và model

1. Gán tay 200 mẫu thật: có không dấu, tiếng lóng, viết tắt, vùng miền.
2. Dựng mốc bằng luật đơn giản và một LLM nhỏ.
3. Muốn chạy tại chỗ: [underthesea](https://github.com/undertheseanlp/underthesea) (Apache-2.0) cho tách từ, nhãn từ loại; phân loại nhiều dữ liệu thì tinh chỉnh [PhoBERT](https://github.com/VinAIResearch/PhoBERT). Đo kèm [BamiBERT](https://huggingface.co/Qualcomm-AI-Research/BamiBERT) khi văn bản dài hoặc ngại bước tách từ: nó đọc văn bản thô, tới 2.048 token, nhưng trang model ghi dành cho nghiên cứu và giáo dục, đọc giấy phép trước khi đưa vào sản phẩm.
4. So theo **nhóm mẫu**, không chỉ trung bình.

- PhoBERT cần đầu vào **đã tách từ** đúng kiểu lúc huấn luyện. Bỏ bước này điểm tụt mà không báo lỗi.
- Bộ chuẩn hóa mặc định của một số tokenizer **xóa dấu** hoặc hạ chữ thường. In thử "Đặng ăn bún" sau bước chuẩn hóa trước khi huấn luyện.
- Giấy phép: `phobert-base-v2` là AGPL-3.0, còn `phobert-base` và `phobert-large` là MIT ([README](https://github.com/VinAIResearch/PhoBERT), tra 27/12/2026); VnCoreNLP GPL theo hồ sơ trong kho. Kiểm lại ở trang gốc trước khi nhúng vào sản phẩm đóng.

## Chọn LLM

Bảng công khai chỉ để lọc còn 2–3 ứng viên, vì đề có thể đã nằm trong dữ liệu huấn luyện. Chọn bằng 50–100 ca của mình: cùng prompt, cùng tham số, người Việt chấm mù, tách lỗi thành sai nghĩa, văn dịch, bịa, sai dấu. Tính tiền theo **ca**, vì tiếng Việt có thể tốn token hơn tiếng Anh. Ghi ngày và phiên bản, chạy lại khi nhà cung cấp đổi bản.

## Dữ liệu huấn luyện

Mỗi phần có nguồn, quyền dùng **cho dữ liệu** (không chỉ cho mã), ngày lấy. Làm theo thứ tự: tách tập kiểm → lọc trùng giữa hai tập → NFC → che thông tin riêng. Đạt khi trả lời được "câu này lấy từ đâu, được dùng làm gì". Có sẵn trên mạng chưa phải là được phép.
