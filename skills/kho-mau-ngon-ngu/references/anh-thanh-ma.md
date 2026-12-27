# Ảnh hoặc trang có sẵn thành mã

Mục tiêu là dựng lại **luật** sinh ra hình đó. Chép từng con số ở một bề rộng cho ra bản giống ở 1440 px và vỡ ở mọi chỗ khác.

## Chọn đường

| Có gì trong tay | Cách làm |
|---|---|
| Trang của mình, hoặc được phép, còn chạy | Đọc giá trị thật trong trình duyệt |
| Chỉ có ảnh | Dựng đúng phần thấy, ghi rõ phần đoán |
| Ảnh để lấy cảm hứng | Rút **hệ** (màu, chữ, nhịp, bo góc, mật độ), rồi thiết kế nội dung của mình |
| Trang đang chạy của mình cần đẹp hơn | Rút luật vào `DESIGN.md`, áp dần. Không thay cả cây component: luồng, test, trợ năng sẽ vỡ |
| Mã từ v0, Lovable, Stitch | Coi là bản vẽ; xem mục cuối |

## Trang còn chạy: quan sát trước khi viết

Làm theo thứ tự, vì bước sau dựa vào bước trước:

1. **Cái gì làm nó đổi?** Cuộn, bấm, di chuột hay thời gian. Đoán nhầm bước này thì phải viết lại cả khu. Cuộn bằng thao tác thật; lệnh cuộn bằng script có thể bỏ qua thư viện cuộn mượt như Lenis.
2. **Luật co giãn.** Kéo bề rộng từ 320 lên quá cỡ thiết kế: cái gì giữ cỡ, cái gì theo phần trăm, tới đâu thì dừng. Đọc giá trị khai báo trong CSS (`clamp()`, `%`, `fr`), không chỉ số đã tính.
3. **Bản trùng.** Trang Framer thường chứa sẵn cả bản điện thoại lẫn máy tính trong DOM; chỉ đọc bản đang hiện.
4. **Tài nguyên.** Lấy `currentSrc` chứ không lấy `src`. Tệp tên `.png` có thể là AVIF: nhìn mấy byte đầu. Phông tĩnh mà khai là phông biến thiên làm chữ đậm giả.
5. **Ảnh toàn trang trống nửa dưới** thường do khu đó chờ cuộn tới mới hiện. Cuộn hết rồi chụp lại.

Ghi mỗi quan sát thành câu luật: "cột ảnh chiếm 5/12, tối đa 560 px, dưới 768 px xuống dưới chữ".

## Chỉ có ảnh

- Hỏi bề rộng gốc và mật độ điểm ảnh. Ảnh chụp màn Retina rộng 2880 px là thiết kế 1440 px; quên chia đôi thì mọi số gấp hai.
- Dựng **đúng số khu thấy được**. Thiếu bản điện thoại, menu mở, trạng thái lỗi thì tự đề xuất và đánh dấu "không có trong ảnh".
- Ảnh và logo không có tệp: đặt khối đúng tỷ lệ, ghi chú cần tệp nào. Biểu tượng đơn giản thì vẽ lại SVG hoặc dùng bộ của dự án.
- Màu đo từ ảnh JPEG lệch vài đơn vị: gom về bảng ít màu, rồi kiểm tương phản. Cặp trong ảnh không đạt thì chỉnh và nói ra.
- Phông đoán theo hình: nêu 1–2 phông gần nhất **có dấu Việt**, đừng khẳng định đó là phông gốc.

## Vòng so sánh

1. Chụp bản dựng cùng bề rộng, cùng vị trí cuộn, cùng trạng thái, cùng phông đã tải xong.
2. Đặt cạnh hoặc chồng lên ảnh gốc.
3. Sửa lệch **lớn nhất** trước: kích thước khung → khu bị thiếu → chữ → cắt ảnh → khoảng cách nhỏ. Sửa bóng đổ khi khung còn lệch là phí công.
4. Tối đa ba lệch mỗi lượt, rồi chụp lại.
5. Dừng khi phần lệch còn lại do phông hoặc ảnh không có quyền. Liệt kê chúng; không viết "giống hệt".

## Giao cho công cụ sinh màn hình

- Prompt **tạo mới**: nêu nền tảng, mục đích, các khu từ trên xuống, nội dung thật. Dự án trên công cụ đã có design system thì **không** nhét mã màu, tên phông vào prompt: hai nguồn mâu thuẫn cho ra màu lạ (theo stitch-skills). Prompt **sửa** thì được nêu giá trị cụ thể.
- Mỗi lần sửa một ý. Gộp năm ý thì không biết ý nào làm hỏng.
- Quá giờ chờ: kiểm xem màn đã tạo chưa, **đừng gọi lại ngay**; gọi lại là ra hai bản và tốn hai lần tiền.
- Tải bản mới về đè bản đã sửa tay: hỏi hoặc lưu sang tên khác.

## Đưa mã AI sinh vào repo

1. Đọc hết trước khi chép: gói lạ, gọi mạng, khóa nằm trong mã trình duyệt, bảng dữ liệu chưa bật luật quyền.
2. Chia theo khu, mỗi khu viết lại bằng component của dự án. Cùng một nút không được có hai phiên bản.
3. Đổi màu, cỡ chữ, khoảng cách cứng thành token; bỏ gói biểu tượng thứ hai.
4. Đưa chữ ra tệp dịch ngay lúc này; để sau thì phải sửa lại mọi tệp.
5. Thêm trạng thái rỗng, đang tải, lỗi: bản sinh ra gần như luôn thiếu.
6. Qua cùng cổng lint, test, rà mã như mã người viết.
