---
name: kho-mobile
description: "Làm, sửa và phát hành app iOS, Android, React Native, Expo: màn trắng, sập khi mở, bàn phím che ô nhập, nút bị thanh hệ thống đè, danh sách giật, ANR, nút Back, liên kết sâu, quyền, TestFlight, Google Play, cập nhật OTA, thông báo đẩy. Dùng khi viết SwiftUI, Compose hoặc React Native, nâng Expo SDK, đẩy OTA mà máy không đổi, bị App Store hoặc Play từ chối, hỏi app đã lên store chưa, web trên điện thoại phải giống app. Chọn hướng hình thức thì dùng kho-thiet-ke-ui; web thường dùng kho-frontend; dịch app dùng kho-mau-ngon-ngu. Keywords: mobile app, iOS, Android, React Native, Expo, EAS, TestFlight, Google Play, SwiftUI, Jetpack Compose."
---

# App di động

App đã nằm trong máy người dùng thì không gọi về được. Vì vậy ba câu phải trả lời bằng bằng chứng: **bản nào đang chạy trên máy**, nó có chạy ở **bản phát hành** không, và nó đang ở **mức nào** trên store.

## Chọn nhánh

| Tình huống | Đọc |
|---|---|
| React Native, Expo; nâng SDK; màn trắng; danh sách giật | [React Native và Expo](references/react-native-expo.md) |
| Android native, Compose; bàn phím, thanh hệ thống, ANR, R8, 16 KB | [Android](references/android.md) |
| iOS native, SwiftUI; web trên điện thoại cần giống app | [iOS và SwiftUI](references/ios-swiftui.md) |
| Nộp store, bị từ chối, quyền nhạy cảm, OTA không tới máy | [lên store và OTA](references/len-store.md) |
| Chưa biết chọn khung nào | Dựng thử **tính năng khó nhất** trên máy thật cả hai hệ, rồi mới chọn |

## Quy trình

1. **Xác định bản đang chạy.** Ghi: nền tảng, phiên bản hệ điều hành, dòng máy, số bản dựng, loại bản (Expo Go, dev client, thử nội bộ, store), bản OTA nếu có. Người báo "vẫn lỗi" thường đang chạy bản khác bản bạn vừa sửa.
   Xong khi: tái hiện được trên đúng loại bản đó, hoặc ghi rõ là chưa.
2. **Đọc phiên bản từ dự án trước khi viết mã.** `package.json`, `app.json`, Gradle, Xcode. Tra tài liệu đúng phiên bản đó, không tra bản mới nhất. Không tự nâng mức hệ điều hành thấp nhất; đề nghị riêng.
   Xong khi: mỗi API mới dùng đều có trong phiên bản dự án, hoặc có nhánh cho máy cũ.
3. **Phân loại thay đổi.** Chỉ JavaScript và ảnh: OTA được. Chạm mã native, quyền, thư viện native, cấu hình: phải dựng bản mới. Có nghi ngờ thì coi là native.
   Xong khi: kế hoạch ghi rõ đi đường nào và vì sao.
4. **Sửa trên bản phát triển, kết luận trên bản phát hành.** Bản release có R8, không có công cụ gỡ lỗi, và nhanh chậm khác hẳn.
   Xong khi: luồng chính chạy trên bản release, máy thật tầm thấp; không có máy thì ghi "chưa kiểm trên máy thật".
5. **Thử chỗ web không có.** Mở nguội từ liên kết sâu khi chưa đăng nhập; Back ở từng màn; bàn phím hiện ở ô cuối; bị hệ điều hành đóng rồi mở lại; từ chối từng quyền; chữ hệ thống 200%; nâng cấp từ bản cũ còn dữ liệu.
   Xong khi: mỗi mục có kết quả hoặc lý do bỏ qua.
6. **Soát trước khi nộp** theo [lên store](references/len-store.md): quyền, xóa tài khoản, tài khoản thử, tệp bí mật trong gói. Có thư viện native thì chạy `python3 scripts/can_16kb.py app-release.apk`; nộp AAB thì chạy trên tệp `.apks` do `bundletool` sinh từ chính AAB đó.
   Xong khi: script thoát mã 0 và mỗi quyền nhạy cảm có một tính năng nhìn thấy được cần tới nó.
7. **Nộp đúng bản, báo đúng mức.** Nộp bằng mã bản dựng cụ thể. Báo cáo bằng một trong các mức: đã dựng, đã tải lên, xử lý xong, người thử cài được, đã gửi duyệt, đã duyệt, **người dùng tải được**.
   Xong khi: mức báo khớp với màn hình trên App Store Connect hoặc Play Console, không suy từ lệnh chạy xong.
8. **Mở dần và theo dõi.** Bắt đầu từ phần nhỏ người dùng, đặt sẵn số để dừng.
   Xong khi: tỷ lệ sập và ANR sau 24 giờ có số, dưới ngưỡng đã đặt.

## Bẫy

- `{so && <Muc />}` với `so = 0` hoặc `""` trên web chỉ hiện số 0; trên React Native có thể **sập cả app**, vì chữ nằm ngoài `<Text>`. Viết `{so > 0 ? <Muc /> : null}`.
- OTA không mang được mã native. Đẩy lên kênh có bản dựng cũ thiếu thư viện đó là app sập. Đừng "chữa" bằng cách sửa `runtimeVersion` cho khớp.
- OTA thường cần **hai lần mở nguội**: lần đầu tải, lần sau mới chạy. Mở một lần rồi kết luận hỏng là sai.
- `.easignore` **thay thế** `.gitignore`, không cộng thêm. Tạo tệp này mà không chép luật cũ thì khóa và `.env` lọt vào gói tải lên.
- `eas submit` xong không phải đã phát hành. Trên App Store còn "Submit for Review", duyệt, rồi có thể cả nút phát hành tay.
- Hồ sơ dựng tên `production` không quyết định ai nhận bản; `track` của hồ sơ nộp mới quyết định.
- Android 15 vẽ tràn viền: đặt đệm lên khung cha làm nội dung bị cắt cứng ở mép; phải đưa vào phần đệm **bên trong** danh sách. Đệm bàn phím hai lần tạo khoảng trống lớn trên bàn phím.
- `zipalign -c` thiếu `-P 16` chỉ kiểm mức 4 KB, nên báo đạt nhầm; có `-P 16` thì vẫn không thấy lỗi nằm trong `.so` (LOAD, GNU_RELRO). Căn lại gói không chữa được thư viện dựng sai; phải lấy bản dựng lại. Từ 1/2/2027 Play không nhận bản cập nhật chưa đạt.
- Xóa tài khoản mà mã chỉ gọi `logout()` hoặc dọn cache là chưa đạt chính sách Play.
- Mã SwiftUI cũ vẫn dựng không cảnh báo: nhiều API được đánh dấu bỏ ở mức "mềm". Không có cảnh báo không phải là API hiện hành.
- Điểm mượt đo trên giả lập hoặc bản debug không nói gì về máy người dùng.

## Kiểm trước khi báo xong

- [ ] Ghi rõ đã thử trên máy nào, hệ nào, bản release hay debug, số bản dựng nào.
- [ ] Mở nguội, Back, bàn phím, từ chối quyền, mất mạng giữa lúc gửi đều đã thử.
- [ ] Danh sách tệp trong gói tải lên không có khóa, `.env`, chứng chỉ.
- [ ] Mức phát hành ghi đúng chữ trên màn hình của store.
- [ ] Đo tốc độ: cùng máy, cùng bản release, có số trước và sau; không cải thiện thì đã hoàn tác.
- [ ] Phần chưa thử (iOS thật, VoiceOver, máy gập) đã liệt kê.

## Cần người quyết

Gửi duyệt và phát hành ra công chúng; tăng phần trăm; đẩy OTA lên kênh production; đổi kênh của bản đã phát hành; chấp nhận điều khoản, giá, thuế; thu hồi hoặc tạo lại khóa ký; khai báo mã hóa và dữ liệu; bỏ hệ điều hành cũ. Mật khẩu và mã xác thực do chủ tài khoản tự nhập.

## Giao lại

Bản dựng (số, mã, commit), mức hiện tại trên từng store, máy đã thử, thay đổi native hay OTA, cách lùi, việc chủ tài khoản phải tự làm, phần chưa kiểm.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
