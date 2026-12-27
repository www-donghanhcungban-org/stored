# Dữ liệu huấn luyện

## Thứ tự làm

1. Cất bộ chấm trước tiên. Ghi mã băm từng ca để máy kiểm được phép giao.
2. Gom ví dụ thật, đúng dạng lúc dùng thật: cùng lời nhắc hệ thống, cùng độ dài, cùng lỗi chính tả.
3. Quét bí mật và dữ liệu cá nhân. Mô hình có thể đọc lại nguyên văn; xóa khỏi tệp sau khi huấn luyện là quá muộn.
4. Bỏ trùng nguyên văn, rồi bỏ gần trùng theo nghĩa. wshobson khởi đầu ở độ tương tự khoảng 0,92; đọc 20 cặp sát ngưỡng để chỉnh cho dữ liệu của mình.
5. Bỏ gần trùng **với bộ chấm**, không chỉ trong nội bộ tập học.
6. Chia theo khách, theo tài liệu hoặc theo thời gian. Chia ngẫu nhiên từng dòng làm rò khi nhiều dòng cùng một nguồn.
7. Đọc tay 100 dòng. Lỗi trên mức đã đặt thì sửa quy ước rồi làm lại, đừng vá từng dòng.

## Bao nhiêu là đủ

Các nguồn không thống nhất:

| Nguồn | Nói gì |
|---|---|
| Trang nền của kho, dẫn hướng dẫn của OpenAI | Bắt đầu từ 50 ví dụ viết kỹ |
| Unsloth | Tối thiểu khoảng 100, trên 1.000 thì tốt hơn |
| wshobson dataset-curation | Sàn khoảng 1.000 dòng cho SFT |

Cách chọn: viết 50 ví dụ kỹ để kiểm **đường ống và quy ước nhãn**, chạy thử, rồi tăng gấp đôi từng đợt và chấm lại. Đường điểm phẳng thì dừng thêm dữ liệu cùng loại, tìm loại ca còn sai. Con số 1.000 là để có kết quả vững, không phải điều kiện để bắt đầu.

## Dữ liệu sinh bằng mô hình

- Hạt giống phải là dữ liệu thật; giữ ít nhất 25% dữ liệu thật trong tập cuối (wshobson).
- Lọc nặng tay. Tỷ lệ giữ lại 10–30% là bình thường (wshobson); giữ gần hết thường nghĩa là bộ lọc không làm việc.
- Đừng để một mô hình vừa sinh vừa chấm. Có đáp án thì chấm bằng mã.
- Tiếng Việt sinh ra hay bị giọng dịch. Cho người đọc mẫu và ghi các cụm lặp vào bộ lọc.
- Đọc điều khoản của mô hình sinh: một số cấm dùng đầu ra để huấn luyện mô hình cạnh tranh.

## Chống quên

Trộn 10–30% dữ liệu tổng quát vào tập học (wshobson). **Thay** dòng chứ không cộng thêm, để số bước không đổi và so được với lần chạy trước. Không trộn thì khả năng chung hay tụt mà bộ chấm việc chính không thấy.

## Dạy đúng hành vi

- Mỗi ví dụ mà câu trả lời chứa dữ kiện không có trong đầu vào là một bài dạy bịa. Thêm ca "không đủ thông tin" với câu trả lời đúng là nói thiếu gì.
- Dạy gọi công cụ thì giữ nguyên tên và khuôn tham số thật, kèm ca **không** nên gọi.
- Mọi ví dụ đều dài thì mô hình luôn viết dài. Khớp phân bố độ dài với lúc dùng thật.
- Lấy nhật ký chạy thật làm dữ liệu: chỉ giữ lượt có tín hiệu kết quả rõ (người dùng nhận, test qua). Lượt không ai phàn nàn chưa phải lượt đúng.

## Định dạng

SFT giữ dạng hội thoại, mỗi dòng một JSON:

```json
{"messages": [
  {"role": "system", "content": "..."},
  {"role": "user", "content": "..."},
  {"role": "assistant", "content": "..."}
]}
```

- Không tự áp mẫu hội thoại rồi lưu chuỗi. Lưu chuỗi là khóa dữ liệu vào một mô hình và mở đường cho lỗi hai token mở đầu.
- Cặp sở thích: `prompt`, `chosen`, `rejected`. Hai vế chỉ nên khác nhau ở điều cần dạy.
- Kiểm lúc nạp: vai xen kẽ đúng, lượt cuối là `assistant`, không nội dung rỗng, không dòng nào vượt độ dài tối đa (vượt là bị cắt mất **cuối** câu trả lời).

## Phiếu dữ liệu

Ghi cạnh tệp, thiếu mục nào thì ghi "không rõ" chứ đừng bỏ trống:

- nguồn và quyền dùng của từng phần, ngày lấy;
- số dòng trước và sau mỗi bước lọc, tỷ lệ thật trên tổng hợp;
- mô hình sinh, lời nhắc sinh, cách lọc;
- cách bỏ trùng và kết quả giao với bộ chấm;
- mẫu hội thoại đã kiểm với mô hình nào, có gói nhiều mẫu vào một chuỗi hay không;
- mã băm của tệp cuối.
