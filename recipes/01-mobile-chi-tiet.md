# 01 · App di động theo từng loại việc

Hạng mục `mobile` tách thành 11 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung nằm ở [trang nhóm 01](01-giao-dien-web-app.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Quy định của hai kho ứng dụng đổi mỗi năm, nên mở lại trang gốc trước khi nộp.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Nền | [1 Chọn cách làm](#1-chọn-cách-làm-app) · [2 Điều hướng, vòng đời](#2-điều-hướng-và-vòng-đời) · [3 Giao diện cảm ứng](#3-giao-diện-cảm-ứng) |
| Dữ liệu và quyền | [4 Mạng yếu, ngoại tuyến](#4-mạng-yếu-và-ngoại-tuyến) · [5 Thông báo](#5-thông-báo-đẩy) · [6 Quyền, dữ liệu riêng](#6-quyền-và-dữ-liệu-riêng) |
| Chất lượng | [7 Mượt và khởi động](#7-mượt-và-khởi-động-nhanh) · [8 Kiểm thử](#8-kiểm-thử-trên-máy) |
| Phát hành | [9 App Store](#9-lên-app-store) · [10 Google Play](#10-lên-google-play) · [11 Sau phát hành](#11-sau-phát-hành) |

**Thứ tự cho app mới:** 1 → 2 → 3 → 8 → 6, và làm thử 9, 10 với bản rỗng ngay tháng đầu. Đăng ký tài khoản, ký ứng dụng và chờ duyệt thường lâu hơn dự tính.

## Nền

### 1. Chọn cách làm app

1. **Chuẩn bị:** cần gì từ máy: camera, Bluetooth, chạy nền, thanh toán; nhóm biết ngôn ngữ nào; máy rẻ nhất của người dùng.
2. **Bắt đầu từ:** hỏi web có đủ không. Cần app: [expo/expo](../13-dev-stack-devops/README.md#anhkysuai-expo-expo) trên [react/react-native](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-identity-react-native) nếu nhóm biết React; [flutter/flutter](../13-dev-stack-devops/README.md#ch-flutter) nếu muốn tự vẽ đồng nhất; [JetBrains/kotlin](../13-dev-stack-devops/README.md#ch-kotlin-multiplatform) hoặc Swift khi dựa nhiều vào hệ điều hành.
3. **Làm:** dựng thử **tính năng khó nhất** trên máy thật cả hai hệ → đo khởi động và dung lượng → kiểm thư viện cần có còn được bảo trì.
4. **Đạt khi:** tính năng khó chạy trên máy tầm trung, bản phát hành; biết phần nào phải viết riêng từng hệ.
5. **Bàn giao:** quyết định, phiên bản hệ điều hành thấp nhất và lý do.
6. **Theo dõi:** chi phí nâng cấp khung mỗi năm.

**Hay hỏng:** chọn theo bản demo trên máy mới nhất; bọc web lại thành app không thêm gì, dễ bị từ chối; quên chi phí nâng cấp.

### 2. Điều hướng và vòng đời

1. **Chuẩn bị:** sơ đồ màn, liên kết sâu nào phải mở được, việc nào không được mất khi bị ngắt.
2. **Bắt đầu từ:** [react-navigation/react-navigation](../13-dev-stack-devops/README.md#anhkysuai-react-navigation-react-navigation) hoặc bộ điều hướng chính thức; mẫu kiến trúc Android: [android/nowinandroid](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-android-nowinandroid).
3. **Làm:** nút Back đúng thói quen từng hệ → lưu nháp liên tục → khôi phục sau khi hệ điều hành đóng app → liên kết sâu có kiểm đăng nhập → xoay màn, chia đôi màn, gập.
4. **Đạt khi:** bật "không giữ hoạt động" trên Android, đi hết luồng không mất dữ liệu; mở liên kết khi app đang tắt vào đúng màn.
5. **Bàn giao:** bảng liên kết sâu, trạng thái được lưu.
6. **Theo dõi:** màn thoát nhiều, phiên bị đóng giữa luồng.

**Hay hỏng:** Back thoát app khi đang ở màn con; cuộc gọi đến làm mất form; chỉ thử lúc app đang mở.

### 3. Giao diện cảm ứng

1. **Chuẩn bị:** việc chính, tay cầm thế nào, dùng ngoài nắng hay khi đi lại.
2. **Bắt đầu từ:** component theo từng hệ, hoặc bộ có sẵn [founded-labs/react-native-reusables](../06-ui-ux-design/README.md#ch-react-native-reusables), [tamagui/tamagui](../06-ui-ux-design/README.md#ch-tamagui-bento), [gluestack/gluestack-ui](../06-ui-ux-design/README.md#ch-gluestack-ui).
3. **Làm:** nút chính trong tầm ngón cái → vùng chạm [48 × 48 dp, cách nhau 8 dp](https://support.google.com/accessibility/android/answer/7101858) theo khuyến nghị Android → vùng an toàn quanh tai thỏ và thanh dưới → bàn phím không che ô đang nhập → chữ hệ thống phóng to vẫn dùng được → mọi thao tác vuốt có cách khác.
4. **Đạt khi:** làm xong việc chính bằng một tay; chữ hệ thống 200% không mất nút; TalkBack và VoiceOver đi hết luồng.
5. **Bàn giao:** ảnh trên máy nhỏ nhất và lớn nhất.
6. **Theo dõi:** chạm nhầm, thao tác bị hủy.

**Hay hỏng:** thu nhỏ bản web; menu ba gạch chứa việc chính; bàn phím số cho ô số điện thoại bị quên.

## Dữ liệu và quyền

### 4. Mạng yếu và ngoại tuyến

1. **Chuẩn bị:** việc nào phải làm được khi mất mạng; dữ liệu cũ bao lâu thì sai.
2. **Bắt đầu từ:** cache cục bộ hiện ngay rồi cập nhật sau; chỉ làm đồng bộ hai chiều khi thật cần.
3. **Làm:** hàng đợi gửi có mã chống trùng → báo rõ đã lưu ở máy hay đã gửi → thử lại giãn dần, không ngốn pin → tải lên tiếp tục được → đổi cấu trúc dữ liệu cục bộ có test.
4. **Đạt khi:** bật chế độ máy bay giữa lúc gửi rồi tắt đi: gửi đúng một lần; nâng cấp từ bản cũ nhất còn hỗ trợ không mất dữ liệu.
5. **Bàn giao:** bảng dữ liệu, thời hạn, luật xung đột.
6. **Theo dõi:** hàng đợi kẹt, dung lượng lưu.

**Hay hỏng:** chỉ thử trên wifi văn phòng; coi "có sóng" là "có mạng"; hiện vòng xoay khi đã có dữ liệu cũ. Chi tiết đồng bộ: [frontend mục 16](01-frontend-chi-tiet.md#16-chạy-ngoại-tuyến-và-đồng-bộ).

### 5. Thông báo đẩy

1. **Chuẩn bị:** mỗi loại thông báo trả lời: người nhận được lợi gì ngay lúc đó.
2. **Bắt đầu từ:** chỉ thông báo giao dịch. Hỏi quyền **sau** khi người dùng thấy lý do, không hỏi lúc mở app lần đầu.
3. **Làm:** chia kênh, cho tắt từng loại → chạm vào mở đúng chỗ → gộp, tôn trọng giờ ngủ → không hiện dữ liệu nhạy cảm ở màn khóa → bỏ mã thiết bị đã hỏng → máy chủ chống gửi trùng.
4. **Đạt khi:** nhận đúng khi app mở, chạy nền và tắt hẳn, trên máy của vài hãng; đăng xuất thì thôi nhận.
5. **Bàn giao:** danh sách loại, giới hạn tần suất.
6. **Theo dõi:** tỷ lệ tắt sau mỗi đợt gửi.

**Hay hỏng:** dùng thông báo giao dịch để quảng cáo; người dùng mới trên máy cũ nhận tin của người trước; dựa vào thông báo cho việc bắt buộc phải tới.

### 6. Quyền và dữ liệu riêng

1. **Chuẩn bị:** bảng: quyền, dùng ở màn nào, từ chối thì sao; dữ liệu mỗi SDK bên thứ ba thu.
2. **Bắt đầu từ:** bỏ quyền không cần; dùng trình chọn ảnh, chọn tệp của hệ thống thay cho quyền đọc hết.
3. **Làm:** hỏi đúng lúc cần, nói lý do → từ chối vẫn dùng được phần còn lại → token cất trong kho khóa của hệ điều hành → không nhúng khóa bí mật vào app, vì ai cũng mở ra được → soát bằng [MobSF/Mobile-Security-Framework-MobSF](../31-software-supply-chain-security/README.md#n2-mobsf) và [harshdhamaniya/mobile-security-skill](../12-ai-security-guardrails/README.md#n2-mobile-security-skill).
4. **Đạt khi:** từ chối mọi quyền mà app không sập; giải nén bản phát hành không thấy khóa; khai báo dữ liệu ở kho khớp với lưu lượng thật.
5. **Bàn giao:** bảng quyền, bảng dữ liệu, chính sách riêng tư.
6. **Theo dõi:** SDK mới thêm, thay đổi dữ liệu của SDK cũ.

**Hay hỏng:** SDK quảng cáo thu nhiều hơn bạn khai; ghi token vào nhật ký; hỏi vị trí "luôn luôn" cho việc chỉ cần một lần.

## Chất lượng

### 7. Mượt và khởi động nhanh

1. **Chuẩn bị:** **bản phát hành** trên máy tầm thấp thật; React Native ở chế độ phát triển [chậm đi rất nhiều](https://reactnative.dev/docs/performance).
2. **Bắt đầu từ:** đo khởi động nguội, vì Android khuyên [tối ưu theo giả định đó](https://developer.android.com/topic/performance/vitals/launch-time); đo điểm mượt bằng [bamlab/flashlight](../30-software-testing-quality/README.md#n2-flashlight).
3. **Làm:** dời việc không cần ra sau khung hình đầu → danh sách chỉ vẽ phần đang thấy → ảnh đúng cỡ, có cache → mỗi khung hình [có 16,67 ms ở 60 khung/giây](https://reactnative.dev/docs/performance) → bỏ `console.log` ở bản phát hành → tìm rò bộ nhớ.
4. **Đạt khi:** cuộn danh sách dài không khựng trên máy tầm thấp; thời gian mở đạt mức đặt trước; dùng 30 phút bộ nhớ không tăng mãi.
5. **Bàn giao:** máy đo, số trước và sau.
6. **Theo dõi:** số thật theo dòng máy, dung lượng cài.

**Hay hỏng:** đo trên giả lập; màn chào giả để che khởi động chậm; tải mọi SDK lúc mở.

### 8. Kiểm thử trên máy

1. **Chuẩn bị:** 4–6 máy theo thống kê người dùng: cũ, rẻ, màn nhỏ, mới nhất.
2. **Bắt đầu từ:** [mobile-dev-inc/Maestro](../11-browser-computer-use-sandbox/README.md#ch-maestro) cho luồng chính vì kịch bản ngắn; [wix/Detox](../30-software-testing-quality/README.md#n2-detox) cho React Native; [leancodepl/patrol](../30-software-testing-quality/README.md#n2-patrol) cho Flutter.
3. **Làm:** logic tách ra test không cần máy → 5 luồng E2E → tay: ngắt cuộc gọi, hết pin, hết chỗ, đổi ngôn ngữ, cập nhật từ bản cũ → phát bản thử nội bộ mỗi tuần.
4. **Đạt khi:** 5 luồng xanh trên cả hai hệ trước mỗi bản; danh sách tay đã đánh dấu.
5. **Bàn giao:** ma trận máy, kịch bản, tài khoản thử.
6. **Theo dõi:** lỗi chỉ xảy ra ở một dòng máy.

**Hay hỏng:** chỉ thử cài mới, không thử nâng cấp; chỉ có máy của lập trình viên; test bấm theo tọa độ.

## Phát hành

### 9. Lên App Store

1. **Chuẩn bị:** tài khoản nhà phát triển, máy Mac hoặc dịch vụ dựng, đọc [hướng dẫn duyệt](https://developer.apple.com/app-store/review/guidelines/) bản hiện hành.
2. **Bắt đầu từ:** nộp bản thử qua TestFlight sớm để lộ vấn đề ký và quyền. Tự động bằng [fastlane/fastlane](../32-platform-delivery-engineering/README.md#anhkysuai-2026-11-23-fastlane).
3. **Làm:** bỏ chữ giả và trang trống → đưa **tài khoản thử** và bật máy chủ → cho tạo tài khoản thì phải cho **xóa tài khoản ngay trong app** → liên kết chính sách riêng tư → không bắt đăng nhập khi chưa cần → ảnh chụp đúng bản thật.
4. **Đạt khi:** người ngoài nhóm theo ghi chú duyệt là vào được mọi phần; bản qua duyệt.
5. **Bàn giao:** ghi chú duyệt, chứng chỉ và hạn, ai giữ tài khoản.
6. **Theo dõi:** hạn chứng chỉ, thay đổi quy định, lý do bị từ chối.

**Hay hỏng:** tài khoản thử hết hạn; giấu tính năng với người duyệt; bán hàng số ngoài cơ chế được phép ở thị trường đó.

**Cần người quyết:** tài khoản trả phí, điều khoản, giá và thuế.

### 10. Lên Google Play

1. **Chuẩn bị:** tài khoản, khóa tải lên, khai báo dữ liệu; đọc yêu cầu với tài khoản mới.
2. **Bắt đầu từ:** kiểm mức API đích. Từ 31/8/2026 app mới và bản cập nhật [phải nhắm Android 16 (API 36)](https://developer.android.com/google/play/requirements/target-sdk); app cũ phải từ API 35 mới tới được người dùng mới. Có ngoại lệ cho đồng hồ, xe, TV.
3. **Làm:** kênh nội bộ → kênh kín → phát hành [theo phần trăm](https://support.google.com/googleplay/android-developer/answer/6346149). Phần trăm **không tự tăng**, chỉ dùng cho bản cập nhật, và dừng lại thì người đã nhận vẫn giữ bản đó.
4. **Đạt khi:** báo cáo trước phát hành không còn lỗi nặng; tăng mức có điều kiện bằng số.
5. **Bàn giao:** điều kiện tăng và dừng, bản sao khóa ở nơi an toàn.
6. **Theo dõi:** cảnh báo chính sách, hạn API năm sau.

**Hay hỏng:** mất khóa ký; nâng API đích sát hạn mà không thử chạy nền và quyền; tưởng có thể kéo bản lỗi về.

### 11. Sau phát hành

1. **Chuẩn bị:** công cụ báo sập, cờ tính năng ở máy chủ, cách ép cập nhật khi khẩn.
2. **Bắt đầu từ:** hai ngưỡng của Google Play: [sập 1,09% và treo (ANR) 0,47%](https://developer.android.com/topic/performance/vitals) theo người dùng, và 8% trên một dòng máy. Vượt là bị xếp "hành vi xấu".
3. **Làm:** xem 24 giờ đầu ở mức phát hành nhỏ → nhóm lỗi theo số người bị → tắt tính năng bằng cờ trước, vá sau → trả lời đánh giá có vấn đề thật.
4. **Đạt khi:** dưới ngưỡng, có khoảng đệm; mỗi lỗi nhóm đầu có chủ.
5. **Bàn giao:** bảng sức khỏe từng bản, bản cũ nhất còn hỗ trợ.
6. **Theo dõi:** tỷ lệ phiên bản, đánh giá, lỗi theo dòng máy.

**Hay hỏng:** máy chủ bỏ API cũ khi app cũ còn dùng; bản đồ gỡ rối không tải lên nên nhật ký sập không đọc được; phát hành 100% chiều thứ sáu.

## Nguồn và giới hạn

Android, Google Play, React Native và Apple đọc ngày 27/12/2026. Hướng dẫn của Apple chỉ đọc nguyên văn một phần; mục xóa tài khoản và chính sách riêng tư lấy qua bản tóm tắt, nên mở lại trước khi nộp. Trang khởi động của Android không nêu ngưỡng giây. Hạn gia hạn API đích (1/11/2026) đã qua. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 06](../06-ui-ux-design/README.md).
