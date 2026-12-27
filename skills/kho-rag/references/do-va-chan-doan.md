# Đo và chẩn đoán

Đọc khi hệ thống đã chạy mà trả lời sai, hoặc khi cần chứng minh một thay đổi là tốt hơn.

## Tìm khâu hỏng sớm nhất

Lấy một câu sai và một câu gần giống nhưng đúng. Ghi lại từng chặng của câu sai:

`tài liệu gốc → được phép xem → có trong chỉ mục → tìm ra → lọt vào prompt → nằm trong yêu cầu gửi model`

Chặng chưa quan sát được ghi `null`, chặng quan sát được là rỗng ghi `[]`. Hai thứ này dẫn tới kết luận khác nhau.

| Mất ở chặng | Thử |
|---|---|
| Nguồn, quyền | Người này có được xem không. Không được thì câu trả lời đúng là "không có", đừng nới quyền |
| Chỉ mục | Tìm nguyên văn câu trong kho đoạn: bị cắt đôi, OCR sai, hay chưa nạp lại |
| Tìm kiếm | Chạy lại bằng vét cạn. Vét cạn ra: chỉnh chỉ mục. Vét cạn cũng không ra: câu hỏi, cách cắt, model nhúng |
| Đóng gói | Đếm token. Đoạn đúng bị cắt đuôi, hoặc bị đoạn trùng đẩy ra |
| Đủ bằng chứng mà vẫn sai | Đưa riêng đoạn đúng cho model. Vẫn sai: lỗi ở prompt hoặc model |

Câu cần ghép nhiều đoạn: liệt kê mọi **tổ hợp đủ** để trả lời, ví dụ `[["hồ sơ","phụ lục","ngoại lệ"],["quyết định"]]`. Thiếu một đoạn trong tổ hợp cuối cùng còn lại là mất câu, kể cả khi model đoán trúng.

Kiểm chéo sau khi sửa: đổi một giá trị trong bản sao tài liệu, câu trả lời phải đổi theo. Xóa đoạn đó, câu trả lời phải chuyển thành không có. Không đổi nghĩa là model đang trả lời theo trí nhớ.

## Chọn số đo

| Câu hỏi thuộc loại | Đo tìm kiếm bằng |
|---|---|
| Một sự kiện, một đoạn | MRR, recall@1–2 |
| Tổng hợp nhiều đoạn | recall@5–10 |
| Có xếp hạng, có rerank | nDCG@k, precision@k |
| Ghép hai đoạn | tỷ lệ câu có **cả hai** đoạn trong k đầu |

Câu trả lời đo riêng: mỗi ý có được đoạn chống đỡ không (đúng hay sai, không chấm thang 1–5), có trả lời đúng câu hỏi không, có từ chối đúng lúc không. Không dùng độ giống câu chữ (ROUGE, cosine) làm số đo chính.

| Đoạn đúng | Bám đoạn | Đúng câu hỏi | Kết luận |
|---|---|---|---|
| Có | Có | Không | Model chú ý nhầm phần, hoặc prompt mơ hồ |
| Có | Không | – | Bịa hoặc hiểu sai đoạn |
| Không | – | – | Lỗi tìm kiếm, sửa trước |

## Lập bộ câu nhanh mà không tự lừa mình

- Câu thật từ nhật ký, email hỗ trợ là tốt nhất.
- Thiếu thì để AI rút một sự kiện từ một đoạn rồi viết câu hỏi chỉ đoạn đó trả lời được. Lọc bỏ câu người thật sẽ không hỏi.
- Câu gài: tìm hai đoạn dùng cùng từ ngữ nhưng không có đáp án, viết câu hỏi mượn từ của chúng.
- Bộ câu do AI viết thường dễ hơn thật vì dùng lại chữ trong đoạn. Luôn có phần câu thật.

## So hai cấu hình

`scripts/do_tim_kiem.py` nhận JSONL, mỗi dòng một câu:

```json
{"id": "q1", "dung": ["d12"], "A": ["d3", "d12"], "B": ["d12", "d9"]}
```

```bash
python3 scripts/do_tim_kiem.py ket-qua.jsonl --k 5
```

Nó in recall@k và MRR của A, B, khoảng tin cậy 95% của mức chênh (lấy mẫu lại theo câu) và số câu hơn, kém. **Khoảng chứa 0, hoặc quá ít câu đổi kết quả (dưới 6 câu hơn khi không có câu kém), thì chưa kết luận được**: thêm câu, đừng thêm độ phức tạp. Số câu cần có phụ thuộc mức tăng muốn thấy, không phụ thuộc kho lớn hay nhỏ.

Câu không có đáp án để `"dung": []`; công cụ bỏ chúng khỏi recall và đếm riêng. Chấm chúng ở bước trả lời.

## Giữ cho khỏi tụt

Chạy bộ câu trong CI khi đổi prompt, model, cách cắt, tham số chỉ mục. Mốc hay dùng: chỉ mục gần đúng giữ trên 95% so với vét cạn (Qdrant). Mức cho câu trả lời thì đặt theo mức hiện tại của bạn.
