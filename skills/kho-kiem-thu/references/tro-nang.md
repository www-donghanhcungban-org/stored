# Kiểm trợ năng

Mặc định WCAG 2.2 mức AA. Máy quét tìm được một phần lỗi; phần còn lại phải thao tác và nhìn.

## Mục lục

- [Chọn kiểu kiểm](#chọn-kiểu-kiểm)
- [Máy quét](#máy-quét)
- [Bàn phím](#bàn-phím)
- [Nhìn và nghe](#nhìn-và-nghe)
- [Đưa vào CI](#đưa-vào-ci)
- [Ghi kết quả](#ghi-kết-quả)

## Chọn kiểu kiểm

| Cần | Làm |
|---|---|
| Tìm lỗi để sửa | Máy quét, bàn phím, rồi xếp theo mức cản trở |
| Bảng đánh giá từng tiêu chí để nộp | Bốn trạng thái cho **mọi** tiêu chí A và AA: đạt, trượt, chưa kiểm, không áp dụng; mỗi ô có bằng chứng |

Thỏa thuận trước: trang nào, trạng thái nào, có được bấm và gửi form không. Một số công cụ tự nhấn mọi phím, đổi giá trị ô, bấm nút "đóng". Chỉ chạy loại đó ở môi trường thử.

## Máy quét

```ts
import AxeBuilder from '@axe-core/playwright';

await page.getByRole('button', { name: 'Thanh toán' }).click();
await expect(page.getByRole('dialog')).toBeVisible();
const kq = await new AxeBuilder({ page })
  .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
  .analyze();
expect(kq.violations).toEqual([]);
```

Quét ở từng **trạng thái**: hộp thoại mở, form báo lỗi, menu mở, danh sách trống, giao diện tối, bề rộng điện thoại. Quét trang vừa tải chỉ thấy phần nhỏ.

Đọc kết quả axe:

| Mục | Nghĩa |
|---|---|
| `violations` | Bằng chứng trượt trong phạm vi luật đó |
| `passes` | Đúng trong phạm vi hẹp của luật, **không** phải đạt cả tiêu chí |
| `incomplete` | Phải người xem. Hay gặp: tương phản trên ảnh nền, lớp trong suốt |
| `inapplicable` | Không có gì để kiểm, không phải "không áp dụng" cho tiêu chí |

Qua máy mà vẫn hỏng:

- `alt` có mặt nhưng là `IMG_2041.jpg`.
- `lang` có mặt nhưng là `en` cho trang tiếng Việt: trình đọc phát âm sai cả trang.
- Ô nhập chỉ có `placeholder`: axe có thể cho qua, người dùng mất nhãn khi bắt đầu gõ.
- Tiêu đề trang giống nhau ở mọi trang.
- Thông báo lỗi hiện ra mà trình đọc không đọc.

## Bàn phím

Đi hết luồng chính, không chạm chuột. Ghi từng chỗ:

1. `Tab` tới được mọi thứ bấm được; thứ tự theo nghĩa của trang.
2. Luôn thấy đang ở đâu; phần đang chọn không bị thanh dính che.
3. `Enter` cho liên kết, `Enter` và `Space` cho nút, phím mũi tên trong nhóm chọn và menu.
4. Mở hộp thoại: tiêu điểm vào trong, không lọt ra sau, `Esc` đóng, đóng xong về lại nút đã mở nó.
5. Không chỗ nào vào được mà không ra được.
6. Đổi giá trị ô chọn không tự chuyển trang.

Dùng `<button>` thật trước khi nghĩ tới `role="button"`. Thêm ARIA sai tệ hơn không thêm: nó che mất nghĩa gốc.

## Nhìn và nghe

- Phóng chữ 200%, và bề rộng 320 px: không mất nội dung, không cuộn hai chiều.
- Tương phản chữ 4,5:1, chữ lớn và viền điều khiển 3:1. Đo cả trạng thái rê chuột, vô hiệu nhìn như bình thường, giao diện tối.
- Vùng chạm từ 24 × 24 px CSS (2.5.8). **Không tính trượt** khi: vòng tròn 24 px đặt giữa ô không chạm ô khác hay vòng tròn của ô nhỏ khác; liên kết nằm trong câu; điều khiển mặc định của trình duyệt; cùng trang có nút khác đủ cỡ làm cùng việc; kích thước bắt buộc phải vậy.
- Không chỉ dùng màu để báo lỗi hay trạng thái.
- Bật giảm chuyển động: hiệu ứng lớn phải dừng.
- Trình đọc màn hình: một luồng chính với NVDA hoặc VoiceOver, do người làm. Cây trợ năng do công cụ xuất không thay được bước này; không làm thì ghi "chưa kiểm".

## Đưa vào CI

- Trang cũ nhiều lỗi: chốt danh sách lỗi hiện có, chặn lỗi mới, giảm dần. Không tắt cả luật.
- Quét ở thành phần dùng chung trước: sửa một nút, khỏi một trăm trang.
- Loại trừ (`exclude`) ghi lý do, chủ và hạn.
- Thêm vài test bàn phím cho hộp thoại, menu, ô gợi ý: đây là loại lỗi quay lại nhiều nhất mà axe không thấy.

## Ghi kết quả

`thành phần · tiêu chí · ai bị cản và cản thế nào · cách tái hiện · cách sửa`. Mức theo cản trở thật: **chặn** (không làm được), **khó** (làm được nhưng vất vả), **nhỏ**. Lời khuyên không thuộc WCAG ghi là khuyến nghị, không gắn số tiêu chí.

Viết "0 lỗi máy ở 12 trạng thái, 9 tiêu chí chưa kiểm", không viết "đạt WCAG".
