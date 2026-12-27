# Trang không hiện, tụt hạng, đổi địa chỉ

Phần này để **tìm ra nguyên nhân**. Sửa mã Next.js, React thì dùng `kho-frontend`.

## Tìm nguyên nhân theo thứ tự, dừng ở chỗ hỏng đầu tiên

1. **Có đúng là tụt không?** So số nhấp, cùng thứ trong tuần, cùng kỳ. Lượt hiển thị, CTR và vị trí trong Search Console sai từ 13/05/2025 đến 27/04/2026 do lỗi ghi nhận của Google; đừng so ba số này qua ngày 27/04/2026, số nhấp không bị ảnh hưởng (theo marketingskills, dẫn trang bất thường dữ liệu của Google).
2. **Tụt ở đâu?** Tách theo trang, truy vấn, thiết bị, quốc gia, và có tên thương hiệu hay không. Tụt đều mọi nơi là lỗi cả trang; tụt một nhóm trang là lỗi mẫu trang; tụt ở truy vấn thương hiệu thường không phải do SEO.
3. **Máy tìm kiếm có tới được không?** Mã trạng thái, `robots.txt`, `noindex` ở cả thẻ meta lẫn header `X-Robots-Tag`, tường lửa và CDN.
4. **Có được chọn làm bản chính không?** Xem "URL chuẩn do Google chọn" ở công cụ kiểm tra URL. Khác với canonical bạn khai thì tìm vì sao.
5. **Nội dung có trong HTML máy chủ trả về không?** Google chạy JavaScript; GPTBot và PerplexityBot thì không.
6. **Hết các bước trên mới nói về nội dung, liên kết, hay cập nhật thuật toán.** Trùng ngày với một đợt cập nhật chưa phải bằng chứng.

Không có quyền vào Search Console thì nói rõ là chưa kết luận được bước 1, 2 và 4, đừng đoán.

## Kiểm bằng script

Lưu HTML **máy chủ trả về** và `robots.txt`, rồi:

```text
python3 scripts/soi_trang.py vi.html=https://vidu.vn/a en.html=https://vidu.vn/en/a --robots robots.txt
```

Script báo: `noindex` bị `robots.txt` che, canonical sai, hreflang sai mã hay không trỏ lại, JSON-LD hỏng hoặc ghi giá, khoảng giá, số sao, số đánh giá không có trên trang, title trùng, trang rỗng khi không có JavaScript, và bot nào vào được. Nó **không** thấy header HTTP, CDN chặn, hay JSON-LD do JavaScript chèn.

Vì thế:

- `curl` không thấy JSON-LD thì chưa được kết luận "không có schema". Kiểm trong trình duyệt bằng `document.querySelectorAll('script[type="application/ld+json"]')` hoặc Rich Results Test.
- Giả `User-Agent` của bot rồi thấy 200 chưa chứng minh bot thật vào được: CDN kiểm theo địa chỉ IP. Xem nhật ký máy chủ.
- Đang rà mà gặp trang chống bot 403 thì dừng, thử lại chậm một lần, không tìm cách vượt. Bỏ mọi số đo từ trang không trả 200.
- Trang nháp, trang nội bộ: không đưa địa chỉ vào công cụ rà bên ngoài.

## robots.txt

- Nhóm nêu tên một bot **thay hẳn** nhóm `*` cho bot đó. Viết riêng nhóm `Googlebot` rồi quên chép lại các dòng cấm chung là mở những chỗ đang cấm.
- `robots.txt` trả 4xx nghĩa là cho vào hết, **trừ 429**: Google coi 429 như 5xx. Trả 5xx nghĩa là cấm hết (RFC 9309); Google dừng quét 12 giờ đầu rồi dùng bản lưu cũ tối đa 30 ngày. Máy chủ lỗi, hay tường lửa giới hạn tốc độ cả tệp này, có thể làm mất cả trang khỏi chỉ mục.
- Muốn gỡ trang khỏi kết quả: **cho vào** và đặt `noindex`. Cấm trong `robots.txt` thì `noindex` không được đọc.
- Nó không bảo vệ dữ liệu. Trang riêng cần đăng nhập.

## Canonical, phân trang, chuyển hướng

- Canonical tuyệt đối, một thẻ, trỏ chính nó, trỏ tới trang trả 200 và được lập chỉ mục. Đây là gợi ý, Google có thể chọn khác.
- Trang 2, 3 của danh sách tự canonical. Đưa hết về trang 1 thì sản phẩm ở trang sau mất đường vào. `rel=next/prev` Google không dùng nữa.
- Chuyển hướng 301 hoặc 308, một bước, tới trang tương đương. Không còn thì 404 hoặc 410. Đổ tất cả về trang chủ bị xem như lỗi 404 mềm.
- Sửa canonical xong Google có thể cần tới hai tuần mới đổi (theo claude-seo).

## Nhiều ngôn ngữ

Phần này để tìm vì sao Google hiện sai bản. Dựng đường dẫn, bộ dịch và thẻ cho từng tiếng thì dùng `kho-mau-ngon-ngu`.

- hreflang phải trỏ **hai chiều** và có cả chính trang đó; thiếu chiều về thì bị bỏ qua.
- Mã sai hay gặp: `vn` (đúng là `vi`), `en-UK` (đúng là `en-GB`), và `vi-VI`, trong đó `VI` là quần đảo Virgin thuộc Mỹ; đúng là `vi-VN`. Chỉ có vùng mà không có ngôn ngữ thì không hợp lệ.
- Bản dịch tự canonical, không trỏ về bản gốc. Ngoại lệ: hai vùng **cùng ngôn ngữ** nội dung gần như nhau thì được chọn một bản chính.
- `x-default` nên có, thiếu không làm hỏng bộ thẻ.
- Đừng tự chuyển người xem theo IP; bot thường đến từ Mỹ.

## Dữ liệu có cấu trúc

- Chỉ khai điều **đang hiện** trên trang. Số sao, số đánh giá, giá trong JSON-LD phải trùng chữ người đọc thấy.
- Đánh giá do chính doanh nghiệp đăng về mình, khai ở `LocalBusiness` hoặc `Organization`, không ra sao trên Google (theo claude-seo, marketingskills).
- Hết tác dụng hiển thị trên Google: `HowTo` từ 09/2023, ô tìm kiếm `SearchAction` từ 11/2024, `FAQPage` từ 07/05/2026. Đang có thì cứ để; đừng thêm mới để mong hiện đẹp hơn.
- Đúng cú pháp không có nghĩa là sẽ hiện. Đừng hứa.

## Đổi tên miền, đổi cấu trúc địa chỉ

1. Trước: xuất danh sách URL có nhấp, có liên kết ngoài, có đơn hàng. Chụp số nền 28 ngày.
2. Bảng cũ → mới từng dòng. Script hoặc truy vấn kiểm: không trùng đích vô lý, không qua hai bước.
3. Đừng đổi giao diện, nội dung và địa chỉ cùng một ngày; tụt thì không biết vì đâu.
4. Ngày đổi: gỡ `noindex` và lệnh cấm của bản thử. Đây là lỗi làm mất cả trang và chỉ cần một dòng để kiểm.
5. Sau: xem 404, canonical Google chọn, đơn hàng theo nhóm trang. Giữ chuyển hướng lâu dài. Có sẵn cách quay lại.

## Tốc độ

LCP ≤ 2,5 giây, INP ≤ 200 ms, CLS ≤ 0,1 ở phân vị 75 của **người dùng thật**. Điểm Lighthouse là số phòng thử, không phải tín hiệu xếp hạng. Trang chậm mà nội dung sai nhu cầu thì sửa tốc độ không cứu được hạng.
