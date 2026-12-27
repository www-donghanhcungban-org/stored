# Đề bài và điều kiện dừng

## Đề bài cho một lần chạy dài

Viết **trạng thái cuối**, không viết hoạt động. "Cải thiện độ phủ test" không bao giờ xong; "`npm test` xanh và mọi tệp trong `src/tien/` phủ từ 90% dòng" thì xong được.

```text
Đích: <trạng thái cuối, quan sát được bằng lệnh>
Chứng minh: chạy <lệnh>, dán đầu ra và mã thoát
Được sửa: <đường dẫn>          Giữ nguyên: test cũ, tệp kiểm, ngưỡng, dữ liệu mẫu
Trần: <số vòng>, <tiền>, <giờ kết thúc>
Dừng sớm khi: <kẹt theo luật dưới>, việc còn lại đều chờ người, chạm trần
Khi dừng chưa xong: báo phần đã chứng minh, việc còn dở ngoài hệ thống, chỗ hổng, phép kiểm kế tiếp
Không: triển khai, gửi ra ngoài, xóa dữ liệu
```

Trước khi chạy, tự hỏi: **cách rẻ nhất để đạt điều kiện này mà vẫn sai là gì?** Rồi bịt lại.

| Điều kiện | Cách lách | Bịt bằng |
|---|---|---|
| Số bản ghi không đổi | Mất một, trùng một | So từng bản ghi, kể cả bản trùng |
| `rg "hamCu"` không ra gì | Xóa luôn nơi gọi | Kèm test của các nơi gọi |
| Test xanh | Sửa hoặc tắt test | Test nằm ngoài vùng được sửa, so với commit gốc |
| Không còn lỗi trong log | Tắt ghi log | Phải có dòng thành công trong log |
| Nhanh hơn 20% | Bỏ bớt việc | Kiểm kết quả giống bản cũ trên cùng đầu vào |

Nối điều kiện bằng **và**, tránh "hoặc": vòng lặp chọn vế dễ. Ngoại lệ là trần của `/goal`, phải ghi ngay trong điều kiện (`or stop after 20 turns`); thấy "Goal ended by its own stop rule" là chạm trần, **không phải** đạt. Lệnh như `/goal` thường chấm bằng cách đọc bản ghi hội thoại, nên đề phải bắt agent in đầu ra ra màn hình; giới hạn độ dài xem tài liệu công cụ.

Thử một ca đúng ở biên nữa: điều kiện quá chặt có thể loại cả lời giải đúng.

## Cổng dừng

Máy quyết, không phải câu "HOÀN THÀNH" của agent.

- Lệnh kiểm nằm ngoài vùng agent được sửa. So với commit gốc trước khi tin.
- Mã thoát ba nghĩa: đạt, không đạt, **không kiểm được**. Loại ba không bao giờ tính là đạt.
- Hook dừng của Claude Code: mẫu trong tài liệu thoát 0 ngay khi `stop_hook_active` là `true`, tức chỉ chặn **một lần** rồi cho dừng dù lệnh kiểm còn đỏ. Làm cổng thì vẫn chạy lệnh kiểm ở mọi lần, tự đếm số lần chặn ra tệp, tới trần mới cho dừng và ghi rõ "chưa đạt". Claude Code cũng tự cho dừng sau 8 lần chặn liền không có lời gọi công cụ (đổi bằng `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`), nên hook cho dừng không có nghĩa là đạt.
- Thử cổng bằng ba ca: xong thật; không thể xong; lệnh kiểm bị hỏng. Ca nào cũng phải dừng đúng cách.

## Trần, đặt đủ cả bốn

| Trần | Ghi chú |
|---|---|
| Số vòng | Vài plugin vòng lặp để mặc định 0 nghĩa là **không giới hạn**; luôn ghi số |
| Tiền | Đặt cả ở trang nhà cung cấp. Không đọc được số đã tiêu hôm nay thì không khởi động |
| Giờ kết thúc | Có giờ tuyệt đối, không chỉ "vài tiếng" |
| Không tiến triển | Đề xuất: 3 vòng liền không có commit mới hoặc phép kiểm mới xanh thì dừng |

"Tiến triển" đo bằng thứ đã qua kiểm, không đo bằng số dòng nhật ký hay số tệp đã sửa.

Chững lại khác với hết trần. Chững: đổi **cách** làm một lần, kiểm giả định chung của các lần thử hỏng. Trần thì luôn thắng, dù agent tin sắp xong.

## Dấu hiệu đang đốt tiền

So tiền với việc **đã gộp**, không so với độ chăm.

- Trên 10 thay đổi xong mà chưa ai đọc: ngừng nhận việc mới, chỉ gộp và sửa (gstack).
- Chạy lại cùng bộ kiểm từ 30 lần và hơn 10 lần cho mỗi thay đổi được gộp (gstack).
- Chạy lại y nguyên một lần đã hỏng. Lần hỏng là manh mối: đổi đề, đổi model hoặc đổi cách.
- Phiên dài thức dậy mỗi vài phút: mỗi lần thức trả tiền lại cả hội thoại. Chờ sự kiện, và mở phiên mới với bản tóm ngắn cho việc mới.

Dừng khẩn cấp: để việc đang gộp, phát hành hay ghi dữ liệu chạy hết bước đó rồi mới dừng; ngắt giữa chừng tệ hơn.

## Được tự quyết đến đâu

Khi không có người, agent gặp chỗ mơ hồ thì chọn cách an toàn, ghi một dòng `Tự quyết: <gì> — <vì sao> — <sai thì mất gì>`, làm tiếp. Báo cáo cuối liệt kê **đủ** các dòng đó.

Chỉ dừng hẳn vì bốn lý do: việc không lùi được; chạm bảo mật; tác động ra ngoài thư mục làm việc; kế hoạch hỏng tới mức đường nào cũng là đoán. Việc khác bị kẹt thì ghi hoãn và làm việc độc lập kế tiếp.
