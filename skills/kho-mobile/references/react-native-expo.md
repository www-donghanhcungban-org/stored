# React Native và Expo

Phần lớn lỗi "chạy ở máy tôi" đến từ **loại bản** khác nhau: Expo Go, dev client và bản release không phải cùng một app.

## Chọn loại bản để thử

| Cần thử | Expo Go | Dev client | Release |
|---|---|---|---|
| Giao diện, logic JavaScript | Được | Được | Được |
| Thông báo đẩy từ xa, App Links, module native riêng | Không | Được | Được |
| OTA, tốc độ, R8, sập lúc khởi động | Không | Không đáng tin | **Bắt buộc** |

Cài gói bằng `npx expo install <gói>`, không `npm install`: lệnh này chọn bản khớp SDK. Sau đó chạy `npx expo-doctor`.

Dự án không commit `ios/` và `android/` thì hai thư mục đó là **đồ sinh ra**: `prebuild --clean` xóa mọi sửa tay. Sửa native qua config plugin. Có commit thì ngược lại: sửa trực tiếp, và đừng chạy `prebuild` khi chưa hỏi.

Kho nhiều gói (monorepo): thư viện native phải nằm trong `package.json` **của app**, không chỉ của gói dùng chung; thiếu thì không được liên kết và chỉ lộ khi chạy.

## Nâng Expo SDK và React Native

Lên từng bản một, dựng cả hai nền ở mỗi bước, commit từng bước. Với React Native trần, đi theo bản so sánh của rn-diff-purge, không cài đè.

Mốc lấy từ expo/skills và callstack (12/2026), kiểm lại ghi chú phát hành trước khi dùng:

- SDK 53 trở lên bật New Architecture mặc định: soát thư viện cũ trước.
- SDK 54 trở lên: Reanimated cần thêm `react-native-worklets`.
- SDK 56 tốn bộ nhớ tăng vọt khi dùng worklets hoặc Reanimated với Hermes V1. Nguồn khuyên từ 55 trở xuống **bỏ qua 56**, lên thẳng 57 với `expo@57.0.17` trở lên. Đây là ngoại lệ của luật "từng bản một"; đừng tự đổi phiên bản Hermes để né.
- SDK 56 trở lên với expo-router: mã app không import thẳng `@react-navigation/*` nữa. Chạy `npx expo-codemod sdk-56-expo-router-react-navigation-replace src` rồi typecheck. Riêng `@react-navigation/native-stack` không có bản thay tương ứng: chuyển sang layout `Stack` của expo-router. Bỏ qua 56 để lên 57 thì bước này vẫn phải làm.
- `expo-av` đã tách thành `expo-audio` và `expo-video`.
- Giữ `expo-constants` khi dùng expo-router, dù mã của bạn không gọi tới.
- React Native 0.79 trở lên đã để bundle Android không nén; đừng thêm `noCompress`. Từ 0.78 trở xuống mới cần.

## Màn trắng, sập

Theo thứ tự hay gặp:

1. Chữ ngoài `<Text>`: `{so && <X/>}` với `0` hoặc `""`. Bật luật lint `react/jsx-no-leaked-render`.
2. Thiếu mã native: thêm gói mà chưa dựng lại bản.
3. Biến môi trường có ở máy, không có lúc dựng trên máy chủ.
4. Lỗi ngay trong tệp khởi động, trước khi bộ bắt lỗi kịp gắn: đọc nhật ký native (`adb logcat`, Console của macOS), không chỉ nhật ký Metro.

## Đăng nhập và điều hướng

Khi mở app, trạng thái đăng nhập đọc từ bộ nhớ máy là bất đồng bộ. Coi "chưa đọc xong" là **trạng thái thứ ba**, giữ màn chào tới khi có kết quả. Coi là "chưa đăng nhập" thì người dùng thấy nháy màn đăng nhập và liên kết sâu bị mất. Lưu đích của liên kết trước khi chuyển sang đăng nhập, xong thì đi tiếp.

Dùng native stack: `Stack` của expo-router, hoặc `@react-navigation/native-stack` khi không dùng expo-router. Ngăn xếp chạy bằng JavaScript chỉ khi cần chuyển cảnh riêng: `expo-router/js-stack` với expo-router từ SDK 56, `@react-navigation/stack` ở dự án khác. Token cất ở `expo-secure-store` hoặc kho khóa tương đương, không ở AsyncStorage.

Biến có tiền tố `EXPO_PUBLIC_` nằm nguyên trong app: ai mở gói ra cũng đọc được.

## Dữ liệu trên màn

- Bốn trạng thái: tải lần đầu, rỗng, lỗi có nút thử lại, có dữ liệu. Làm mới mà lỗi thì **giữ dữ liệu cũ** và báo nhẹ, không thay cả màn bằng trang lỗi.
- `fetch` không ném lỗi với mã 4xx, 5xx; kiểm `response.ok`.
- Gửi lại sau khi mất mạng phải kèm mã chống trùng do máy tạo và giữ nguyên qua các lần thử.

## Danh sách

1. Dài hoặc không biết trước độ dài: FlatList, FlashList hoặc LegendList; không `map` trong `ScrollView`.
2. FlashList **v2 không còn** `estimatedItemSize`; đừng báo thiếu. Danh sách nhiều kiểu dòng thì khai `getItemType`.
3. Ô được **tái dùng** cho dòng khác: trạng thái cục bộ trong ô (đang mở, đã thích) sẽ hiện nhầm dòng. Đưa trạng thái lên theo mã dòng.
4. Ảnh trong dòng: tải bản nhỏ, khoảng 2 lần cỡ hiển thị, không tải ảnh gốc.
5. `keyExtractor` dùng mã dữ liệu, không dùng thứ tự.

Ghi nhớ component (memo) sau khi đo thấy vẽ lại, không rải trước. Dự án bật React Compiler thì với giá trị Reanimated dùng `.get()` và `.set()` thay `.value`.

Không giữ vị trí cuộn bằng `useState`: mỗi khung hình là một lần vẽ lại. Dùng giá trị chia sẻ của Reanimated hoặc `ref`.

## Bàn phím

Khung chat và form dài: `react-native-keyboard-controller` thay `KeyboardAvoidingView`, vì bản có sẵn cư xử khác nhau giữa hai hệ. Trong vùng cuộn đặt `keyboardShouldPersistTaps="handled"`, nếu không lần chạm đầu chỉ đóng bàn phím và người dùng phải bấm nút Gửi hai lần.

## Đo tốc độ

Vòng: đo → sửa một thứ → đo lại cùng máy, bản release → không tốt hơn thì hoàn tác.

- Thời gian mở chỉ tính **mở nguội**. iOS có thể khởi động sẵn app trước khi người dùng bấm; bỏ các lần có biến môi trường `ActivePrewarm`, nếu không số liệu sẽ có những lần "mở mất vài phút".
- JS chậm và luồng giao diện chậm là hai bệnh khác nhau. Chỉ khựng lúc cuộn, JS rảnh: nhìn vào cây view, bóng đổ, ảnh. Cả hai cùng tụt: nhìn vào JS.
- Dung lượng: xem bundle có gì trước khi bỏ gói; nhập từ tệp gom (`index`) kéo theo cả thư viện.
