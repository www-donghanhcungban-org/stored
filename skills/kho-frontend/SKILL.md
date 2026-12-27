---
name: kho-frontend
description: "Viết và sửa mã web phía trình duyệt: form, ô OTP, hộp thoại, bảng và danh sách lớn, tốc độ trang (LCP, INP, CLS), sửa cho dùng được bằng bàn phím và trình đọc màn hình, SEO kỹ thuật, React và Next.js. Dùng khi form gửi hai lần, báo lỗi khó chịu, gõ tiếng Việt bị gửi sớm, bảng nghìn dòng giật, trang tải chậm, điểm Lighthouse thấp, bấm nút bị đơ, layout nhảy, hydration lệch, sửa canonical, noindex. Kiểm và chấm WCAG dùng kho-kiem-thu; chưa rõ vì sao không lên Google dùng kho-marketing-seo; màu, bố cục dùng kho-thiet-ke-ui; app dùng kho-mobile; i18n dùng kho-mau-ngon-ngu. Keywords: frontend, form validation, data table, Core Web Vitals, accessibility, technical SEO, React, Next.js."
---

# Frontend web

Trình duyệt đã làm sẵn phần khó: form, hộp thoại, nút, liên kết, bảng. Dùng phần tử gốc trước, thêm JavaScript đúng chỗ còn thiếu, và **đo trên trang chạy thật** trước khi nói nhanh hơn hay dễ dùng hơn.

## Chọn nhánh

| Tình huống | Đọc |
|---|---|
| Form, ô nhập, OTP, báo lỗi, hộp thoại, cuộn nền | [form và hộp thoại](references/form-hop-thoai.md) |
| Bảng, sắp xếp, danh sách dài, thông báo cho trình đọc màn hình | [bảng và trợ năng](references/bang-tro-nang.md) |
| Trang chậm, đơ, nhảy; điểm Lighthouse; Core Web Vitals | [tốc độ](references/toc-do.md) |
| React, Next.js, SEO, canonical, noindex | [React và SEO](references/react-seo.md) |
| Dựng trang mới có nhiều thứ trên | Quy trình dưới, đọc từng tệp khi tới bước đó |

## Quy trình

1. **Tái hiện trên trang chạy.** Mở đúng URL, đúng thiết bị, ghi lại thao tác và kết quả. Chỉ có mã nguồn thì mọi kết luận về tốc độ là giả thuyết, và nói rõ như vậy.
   Xong khi: có các bước làm ra lỗi, hoặc số đo trước khi sửa.
2. **Chọn phần tử gốc.** `button`, `a`, `form`, `label`, `select`, `dialog`, `table`, `details` trước; ARIA chỉ khi không phần tử nào có vai trò đó. Kiểm tính năng mới bằng mốc Baseline so với trình duyệt dự án phải hỗ trợ.
   Xong khi: mỗi điều khiển tự viết đều có một câu lý do.
3. **Dữ liệu và trạng thái.** Bộ lọc, trang, tab nằm trên URL. Mỗi khối đủ bốn trạng thái: đang tải, rỗng, lỗi có nút thử lại, có dữ liệu. Phản hồi cũ bị bỏ khi truy vấn đổi. Thao tác ghi có khóa chống trùng ở máy chủ.
   Xong khi: gõ tìm nhanh trên mạng chậm không hiện kết quả của chữ cũ; tải lại trang giữ đúng bộ lọc.
4. **Bàn phím và trình đọc màn hình.** Đi hết luồng chỉ bằng bàn phím; rồi nghe lại bằng một trình đọc màn hình.
   Xong khi: làm xong việc chính không cần chuột, focus luôn nhìn thấy, thứ chưa nghe thử được ghi là "chưa kiểm".
5. **Tốc độ.** Tìm chỉ số xấu nhất, chia nó thành phần, sửa phần lớn nhất, đo lại theo [tốc độ](references/toc-do.md).
   Xong khi: `python3 scripts/so_lab.py --truoc truoc/*.json --sau sau/*.json` cho thấy hai khoảng không chồng nhau, hoặc báo là chưa kết luận được.
6. **Máy tìm kiếm**, nếu trang công khai: mã trạng thái, robots, canonical, tiêu đề, nội dung chính có trong HTML trả về.
   Xong khi: `curl` trang đó thấy tiêu đề và chữ chính mà không cần chạy JavaScript.
7. **Kiểm bản dựng thật.** Chạy typecheck, lint, test và bản production, không chỉ `dev`.
   Xong khi: luồng chính chạy trên bản production, console không lỗi, không lệch hydration.

## Bẫy

- `<dialog open>` **không** phải hộp thoại chặn: không có nền phủ, không giữ focus, không đóng bằng Esc. Gọi `showModal()`. Đã gọi thì đừng tự thêm bẫy focus hay `aria-modal`.
- `:invalid` và `aria-invalid="true"` có mặt từ lúc mở trang làm ô trống bị báo sai trước khi gõ. Dùng `:user-invalid`, và chỉ bật `aria-invalid` sau khi kiểm.
- Enter để gửi mà không kiểm `event.isComposing || event.keyCode === 229` sẽ gửi giữa lúc bộ gõ đang soạn chữ. Safari báo `isComposing` là `false` ở đúng phím xác nhận, nên cần cả hai vế.
- `{loi && <div aria-live="polite">{loi}</div>}` thường im lặng: vùng live phải có sẵn trong DOM **trước** khi chữ đổi.
- `loading="lazy"` hoặc hiệu ứng hiện dần trên ảnh đầu trang làm LCP xấu đi. `fetchpriority="high"` cho nhiều ảnh thì bằng không ưu tiên cái nào.
- Server Action của Next.js là địa chỉ công khai: kiểm đăng nhập, quyền và dữ liệu **trong từng action**, không dựa vào middleware hay layout.
- Biến ở mức module trên máy chủ sống qua nhiều yêu cầu: gán người dùng vào đó là làm lộ dữ liệu người này cho người kia.
- Khai báo component bên trong component khác: mỗi lần vẽ là một kiểu mới, ô nhập mất focus sau mỗi phím.
- `robots.txt` chặn một trang thì Google không đọc được `noindex` trong đó, nên trang vẫn có thể hiện. Muốn gỡ thì cho đọc và đặt `noindex`.
- Lighthouse 100 điểm trợ năng không có nghĩa là đạt WCAG; công cụ tự động chỉ thấy một phần lỗi.

## Kiểm trước khi báo xong

- [ ] Gửi form hai lần liên tiếp chỉ tạo một bản ghi; mất mạng giữa chừng không mất chữ đã nhập.
- [ ] Đi hết bằng Tab, Enter, Esc; đóng hộp thoại thì focus về nút đã mở nó.
- [ ] 320 px không cuộn ngang; phóng 200% không mất nút.
- [ ] Số tốc độ ghi kèm thiết bị, mạng, số lần chạy, trung vị và khoảng; số lab không gọi là số người dùng thật.
- [ ] Sửa xong đã chạy lại đúng phép đo ban đầu, và không chỉ số nào khác tệ đi.
- [ ] Phần nào không kiểm được (trình đọc màn hình, máy thật) đã ghi rõ.

## Cần người quyết

Bỏ hỗ trợ trình duyệt cũ; gỡ thẻ quảng cáo, chat, đo lường; chặn hoặc cho lập chỉ mục cả thư mục; đổi URL đã có thứ hạng; thu thập thêm dữ liệu người dùng; thêm thư viện lớn.

## Giao lại

Các bước tái hiện, nguyên nhân, thay đổi, bảng số trước và sau, lệnh để chạy lại phép đo, danh sách chưa kiểm và rủi ro còn lại.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
