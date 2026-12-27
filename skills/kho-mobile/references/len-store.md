# Lên store và cập nhật OTA

"Lệnh chạy xong" và "người dùng tải được" cách nhau nhiều bước. Mỗi bước có màn hình riêng để chứng minh.

## Thang trạng thái

| Mức | Chứng minh bằng | App Store | Google Play |
|---|---|---|---|
| Đã dựng | Mã bản dựng, commit | `.ipa` | `.aab` |
| Đã tải lên | Nhật ký của lượt nộp, không phải dòng "đã xếp hàng" | Còn chờ Apple xử lý | Vào track |
| Người thử cài được | Người thử mở app thấy đúng số bản | Nội bộ tối đa 100 người; ngoài tối đa 10.000, cần duyệt beta; bản hết hạn sau 90 ngày | Track `internal` |
| Đã gửi duyệt | Trạng thái trong bảng điều khiển | "Add for Review" **chưa** gửi; phải bấm "Submit for Review" | Thay đổi đã gửi đi duyệt |
| Đã duyệt | Trạng thái | Phát hành tay thì đứng ở "Pending Developer Release" | |
| Người dùng tải được | Mở trang store bằng máy khác | Chia đợt 7 ngày: 1, 2, 5, 10, 20, 50, 100% | Phần trăm **không tự tăng** |

## Dựng và nộp bằng EAS

```bash
npx --yes eas-cli@latest build -p ios --profile production
npx --yes eas-cli@latest build:view BUILD_ID --json
npx --yes eas-cli@latest submit -p ios --profile production --id BUILD_ID
```

- Luôn nộp bằng `--id`. Nộp "bản mới nhất" có thể là bản của nhánh khác.
- Android: `track` nhận `internal`, `alpha`, `beta`, `production`; `releaseStatus` nhận `draft`, `inProgress`, `halted`, `completed`; mở dần cần `inProgress` kèm `rollout` như `0.1`. App phải được tạo sẵn trong Play Console.
- Số bản: `"appVersionSource": "remote"` và `"autoIncrement": true`. Dự án native tự sinh `Info.plist` có thể vẫn ra bản số 1 dù bảng EAS tăng đều; kiểm trong archive.
- Trước lượt dựng đầu và mỗi khi đổi `.easignore`: xem danh sách tệp thật sẽ tải lên.
- Bị trả về vì nội dung gói: sửa rồi dựng bản mới. Bị chặn vì tài khoản, thỏa thuận, thuế: dùng lại gói cũ sau khi chủ tài khoản xử lý.
- Khai báo mã hóa (`ITSAppUsesNonExemptEncryption`) theo thực tế app dùng, không điền `false` chỉ để hết câu hỏi.

## Soát trước khi nộp

- [ ] App có tạo tài khoản thì có **xóa tài khoản trong app**, gọi máy chủ xóa dữ liệu thật; Play cần thêm một địa chỉ web để yêu cầu xóa.
- [ ] Tài khoản thử cho người duyệt: không hết hạn, không kẹt mã OTP, có dữ liệu mẫu; máy chủ đang bật.
- [ ] Bảng khai báo dữ liệu khớp với thứ SDK bên thứ ba thật sự gửi. Gửi dữ liệu ngầm mà không khai là lỗi nặng nhất trong bộ kiểm của Google.
- [ ] Không còn chữ giả, nút chưa làm, liên kết chính sách riêng tư hỏng.
- [ ] Từ 31/8/2026, app mới và bản cập nhật trên Play phải nhắm API 36 ([trang chính thức](https://developer.android.com/google/play/requirements/target-sdk)).
- [ ] Play, app có mã native: đạt trang nhớ 16 KB; từ 1/2/2027 bản cập nhật chưa đạt không phát hành được. Cách kiểm ở tệp [Android](android.md).
- [ ] App Store: dựng bằng Xcode 26 trở lên với SDK 26 trở lên (từ 28/4/2026), mức iOS thấp nhất từ 13 (từ 9/9/2026) ([trang chính thức](https://developer.apple.com/news/upcoming-requirements/)). Dựng bằng SDK iOS 27 thì phải khai màn khởi động (`UILaunchScreen`), theo twostraws.
- [ ] Hàng số bán qua cơ chế thanh toán mà store cho phép ở thị trường đó; người quyết xác nhận.

### Quyền hay bị từ chối trên Play

| Quyền | Chỉ hợp lệ khi | Thay bằng |
|---|---|---|
| Đọc hết ảnh, video | Việc chính của app cần cả thư viện | Photo Picker |
| `MANAGE_EXTERNAL_STORAGE` | Quản lý tệp, diệt virus, sao lưu | Bộ chọn tệp hệ thống |
| Vị trí nền | Tính năng nhìn thấy được, cần khi app đóng | Vị trí lúc dùng app |
| `USE_EXACT_ALARM` | Báo thức, lịch | Báo thức không chính xác, WorkManager |
| Danh bạ | Việc chính cần cả danh bạ | Contact Picker (API 37), `Intent.ACTION_PICK` ở máy cũ hơn |

Quảng cáo và đo lường **không bao giờ** là lý do hợp lệ. Vị trí nền cần màn giải thích riêng trước hộp hỏi quyền, nói thẳng "vị trí" và "cả khi app đóng". Quyền có thể đến từ SDK: đọc manifest **đã gộp**, không chỉ tệp của bạn.

Bị từ chối: chép nguyên văn lý do, tìm đúng bản và màn bị nêu, sửa hoặc trả lời kèm bằng chứng. Đừng nộp lại y nguyên.

## OTA

Một bản cập nhật chỉ tới máy khi khớp cả ba: **nền tảng**, **runtime version**, và **kênh của bản dựng trỏ tới đúng nhánh**.

Đẩy rồi mà máy không đổi, kiểm theo thứ tự và dừng ở chỗ sai đầu tiên:

1. Đúng dự án, đúng nền tảng? `npx --yes eas-cli@latest update:list --all`.
2. Máy đang chạy bản release có `expo-updates`, không phải Expo Go hay dev client?
3. Runtime version **trong bản đã cài** trùng của bản cập nhật?
4. Kênh **trong bản đã cài** là gì? Bản dựng trước khi khai kênh thì không có kênh.
5. Kênh đang trỏ nhánh nào, và bản nào đang hiệu lực trên nhánh đó? Xem trang dự án trên EAS.
6. Đã tắt hẳn và mở lại **hai lần**, có mạng?

Không chữa bằng cách:

- Đổi `runtimeVersion` cho khớp bản cũ: JavaScript mới gọi mã native không có, app sập.
- Tăng `fallbackToCacheTimeout`: mọi người mở app chậm hơn, nguyên nhân còn nguyên.
- Đẩy lại nhiều lần: thêm nhiễu, không thêm bằng chứng.

Khi đẩy:

- Hỏi trước xem đẩy OTA lúc này có an toàn cho bản đã cài không: dòng `ota` của `npx --yes @expo/agent-cli@latest status`. "An toàn" không có nghĩa là máy sẽ nhận được.
- Từ SDK 55 lệnh cần `--environment`; thiếu thì biến môi trường trong gói có thể sai.
- Đẩy lên kênh thử trước, cùng runtime, xác nhận trên máy rồi mới sang production.
- `channel:edit` đổi đích của **mọi bản đã cài** trên kênh đó ngay ở máy chủ: cần người quyết.
- Theo dõi bằng `update:insights <mã nhóm>`; tỷ lệ mở lỗi tăng thì xin người quyết rồi lùi: `npx --yes eas-cli@latest update:rollback <mã nhóm HỎNG>`. Mã này phải là nhóm **mới nhất** của nhánh và runtime đó, không phải nhóm muốn quay về; lệnh tự phát lại nhóm liền trước, hoặc về bản nhúng sẵn nếu không có (eas-cli 28.5). Máy đã nhận bản lỗi vẫn cần mở nguội lại mới nhận bản lùi.

OTA không dùng để đổi mục đích app sau khi được duyệt.

## Sau phát hành

Google Play xếp "hành vi xấu" khi sập từ 1,09% hoặc ANR từ 0,47% số người dùng, hoặc 8% trên một dòng máy; giữ máy thức nền (partial wake lock) quá mức từ 5%. Từ 15/2/2027 vượt ngưỡng bộ nhớ, bộ nhớ bitmap, hoặc tối ưu DEX dưới 25% ở app có từ 10 MB DEX (bật R8) cũng có thể giảm hiển thị trên Play ([Android vitals](https://developer.android.com/topic/performance/vitals)). Đặt mức dừng của mình thấp hơn, đề xuất một nửa. Dừng mở dần thì người đã nhận vẫn giữ bản lỗi: cách chữa là tắt bằng cờ máy chủ, OTA nếu chỉ hỏng JavaScript, hoặc bản mới có số cao hơn.

Tải `mapping.txt`, dSYM và source map lên công cụ báo sập **cho từng bản**; thiếu thì vết sập không đọc được.
