---
name: kho-kiem-thu
description: "Viết, sửa và giữ khỏe bộ kiểm thử tự động: test đơn vị, tích hợp, E2E Playwright, cổng CI, test chập chờn, kiểm tải k6, so ảnh giao diện, kiểm trợ năng WCAG, mutation, property-based. Dùng khi nói 'viết test cho phần này', 'test lúc xanh lúc đỏ', 'chạy ở máy thì qua mà CI đỏ', 'test trong CI chậm quá', 'web chịu được bao nhiêu người', 'test xanh mà vẫn lỗi', 'ảnh chụp cứ lệch', 'kiểm người khiếm thị dùng được không'. Sửa lỗi trợ năng trong mã web dùng kho-frontend; build image, triển khai trong CI dùng kho-devops; rà lỗ hổng dùng kho-bao-mat. Keywords: unit test, e2e, Playwright, flaky, CI gate, k6 load test, visual regression, a11y, axe, coverage, TDD, mutation testing."
---

# Kiểm thử tự động

Một test chỉ có giá trị khi **đã thấy nó đỏ vì đúng lỗi cần bắt**. Test xanh ngay từ lần đầu chưa chứng minh gì, và bộ test xanh vì không chạy test nào trông y hệt bộ test xanh vì mọi thứ đúng.

## Chọn nhánh

| Tình huống | Đọc |
|---|---|
| Viết test cho mã, sửa lỗi, test xanh mà vẫn lọt lỗi | [viết test đáng giữ](references/viet-test.md) |
| Luồng trên trình duyệt, so ảnh | [E2E và so ảnh](references/e2e-va-anh.md) |
| Lúc xanh lúc đỏ, chỉ đỏ ở CI, CI chậm, dựng cổng | [chập chờn và CI](references/chap-chon-va-ci.md) |
| Chịu bao nhiêu người, chậm khi đông | [kiểm tải](references/kiem-tai.md) |
| Bàn phím, trình đọc màn hình, WCAG | [trợ năng](references/tro-nang.md) |
| Dự án chưa có test nào | 3 luồng E2E hỏng là mất tiền, rồi test đơn vị ở chỗ sắp sửa. Không phủ ngược cả repo |

## Quy trình

1. **Gọi tên lỗi cần bắt.** Viết: "test này đỏ khi …" bằng một thay đổi mã cụ thể. Không gọi được tên thì chưa viết.
   Xong khi: mỗi test dự kiến có một câu như vậy, và đó là lỗi, không phải một quyết định thiết kế.
2. **Xem repo đang chạy test thế nào.** Lệnh, thư viện, fixture có sẵn, test gần giống. Thêm một dòng vào test dạng bảng tốt hơn viết tệp mới gần trùng.
   Xong khi: chạy được một test có sẵn và biết thời gian của nó.
3. **Chọn tầng thấp nhất còn thấy được lỗi đó.** Phép tính: đơn vị. Truy vấn, giao dịch, quyền: tích hợp với cơ sở dữ liệu thật. Chỉ lộ khi nhiều phần ghép trên trình duyệt: E2E.
   Xong khi: nói được vì sao tầng thấp hơn không bắt được.
4. **Viết và nhìn nó đỏ.** Đỏ ở **câu khẳng định của chính nó**, không phải lỗi import hay thiếu fixture. Sửa lỗi: đỏ trên mã đang lỗi. Test cho mã đã đúng sẵn: tạm phá mã một dòng để thấy đỏ, rồi trả lại.
   Xong khi: có dòng thông báo đỏ đúng ý, chép vào ghi chú.
5. **Làm cho xanh bằng cách sửa mã**, mức nhỏ nhất. Mỗi vòng một hành vi.
   Xong khi: test xanh, `git diff` không còn dòng phá tạm.
6. **Chạy cả bộ của repo**, không chỉ tệp mình viết. Đọc số test đã chạy và số bị bỏ qua.
   Xong khi: số test tăng đúng bằng số vừa thêm; test đỏ có sẵn được nêu tên trong báo cáo.
7. **Thử độ bền.** Test chạm thời gian, mạng, trình duyệt, dữ liệu chung: chạy lặp và chạy song song trước khi gộp. Số lần theo `python3 scripts/chap_chon.py so-lan --ty-le 0.05`.
   Xong khi: đủ số lần liên tiếp xanh.

## Bẫy

- Giá trị mong đợi tính bằng chính công thức của mã thì không bao giờ sai được. Dùng số viết tay, ví dụ từ đặc tả, hoặc nguồn độc lập.
- Kiểm vật giả (`expect(mock).toHaveBeenCalled`) chỉ chứng minh vật giả được gọi. Giả ở ranh giới hệ thống: dịch vụ ngoài, đồng hồ, số ngẫu nhiên. Không giả mã của mình.
- Vật giả trả thứ mà dịch vụ thật không bao giờ trả. Lấy từ phản hồi ghi lại, đủ trường, kể cả trường test không đọc.
- 20 lần xanh liên tiếp vẫn hợp với một test hỏng 14% số lần. Muốn loại trừ mức hỏng 5% cần 59 lần xanh.
- Tự chạy lại cho xanh giấu lỗi thật của sản phẩm. Chạy lại để **lấy vết**, và đếm lần "đỏ rồi xanh" là hỏng cần xử lý. Báo cáo JUnit của Playwright mặc định **không ghi** lần đỏ đó, nên "chưa thấy chập chờn" có thể là giả.
- `networkidle` không phải "trang đã sẵn sàng": trang có kết nối dài thì treo, trang gọi API muộn thì qua sớm. Chờ thứ người dùng thấy.
- Trong GitHub Actions, việc bị bỏ qua do `if:` được tính là đạt. `lệnh | tee log` có thể nuốt mã lỗi. Job gộp phải kiểm từng kết quả bằng `success`.
- k6 `check` hỏng không làm lần chạy đỏ, còn ngưỡng đặt trên số đo **không có mẫu nào** thì luôn đạt.
- Cho lệch 1% điểm ảnh trên khung 1280 × 720 là cho mất 9.216 điểm, bằng một nút 96 × 96.
- axe không báo lỗi không có nghĩa là đạt WCAG. "Chưa kiểm" là một kết quả và phải hiện trong báo cáo.
- Độ phủ dòng nói dòng nào **đã chạy**, không nói dòng nào được kiểm.

## Kiểm trước khi báo xong

- [ ] Mỗi test mới đã được thấy đỏ vì đúng lý do; có dòng thông báo làm bằng chứng.
- [ ] Đã chạy lệnh test của cả repo; báo số chạy, số đỏ, số bỏ qua.
- [ ] Không thêm `skip`, `only`, nới ngưỡng, tăng thời gian chờ, hay `sleep` để qua.
- [ ] Test chạy được một mình, đảo thứ tự, và song song với chính nó.
- [ ] Không gọi dịch vụ thật, không dùng tài khoản hay dữ liệu người thật.
- [ ] Có câu "bộ test này **không** bắt được: …".

## Cần người quyết

Kiểm tải hoặc tiêm lỗi vào hệ thống đang phục vụ khách; bắn tải vào dịch vụ của bên thứ ba; xóa test có sẵn; chấp nhận ảnh gốc mới khi giao diện đổi; thêm thư viện kiểm thử mới vào dự án; tắt hoặc nới một cổng CI; tuyên bố đạt WCAG.

## Giao lại

Lỗi nào giờ bắt được, bằng test nào; lệnh chạy và thời gian; số chạy, đỏ, bỏ qua; bằng chứng đã thấy đỏ; phần chưa kiểm và rủi ro; test chập chờn còn lại kèm chủ và hạn.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
