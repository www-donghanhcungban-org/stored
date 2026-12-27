# iOS, SwiftUI và web giống app

AI viết SwiftUI thường ra mã của vài năm trước: vẫn dựng được, không cảnh báo, nhưng sai ở máy mới. Mốc dưới theo SwiftUI-Agent-Skill 2.0 (Xcode 27.1, iOS 27, Swift 6.4).

## Đổi thói quen cũ

| Cũ | Hiện hành |
|---|---|
| `.tabItem { }` | `Tab("Tên", systemImage:) { }` trong `TabView` |
| `foregroundColor` | `foregroundStyle` |
| `ObservableObject`, `@Published`, `@StateObject` | `@Observable` kèm `@MainActor`, giữ bằng `@State private` |
| `NavigationView` | `NavigationStack` hoặc `NavigationSplitView` |
| `onTapGesture` để làm nút | `Button`: có sẵn vai trò, bàn phím, VoiceOver |
| `UIScreen.main.bounds`, kiểm iPad bằng `idiom` | Size class, `containerRelativeFrame` |
| Chừa cứng 34 điểm cho thanh Home | Vùng an toàn của hệ thống |

Chỉ dùng cột phải khi mức iOS thấp nhất của dự án cho phép. Dự án đang chạy với cột trái thì sửa đúng việc được giao và **đề nghị** hiện đại hóa riêng.

## Lỗi chạy sai mà không báo

- **Danh tính trong `ForEach`:** dùng `id` của dữ liệu. Dùng chỉ số thì xóa một dòng làm trạng thái nhảy sang dòng kế. `UUID()` tạo trong `body` hoặc trong thuộc tính tính toán là mỗi lần vẽ một danh sách mới: mất hiệu ứng, mất focus, giật.
- **`@State` không `private`:** nơi khác truyền giá trị vào được nhưng chỉ có tác dụng lần đầu. Ở Xcode 27, nguồn còn ghi biểu thức khởi tạo có thể chạy lại.
- **`@AppStorage` trong lớp `@Observable`** không làm giao diện cập nhật. Đặt nó ở view.
- **Hàm mở rộng kiểu `View.if(dieuKien)`** đổi kiểu của view khi điều kiện đổi, nên mất trạng thái và hiệu ứng. Đặt điều kiện trong giá trị: `.opacity(an ? 0 : 1)`.
- **Trộn hai kiểu điều hướng:** `NavigationLink(destination:)` và `navigationDestination(for:)` trong cùng một `NavigationStack` cho hành vi lạ. Chọn kiểu theo giá trị; liên kết sâu chỉ là gán mảng đường dẫn.
- **Tìm kiếm do người dùng gõ:** `localizedStandardContains()`, không `contains()`. Nó bỏ qua hoa thường và dấu; với tiếng Việt vẫn phải thử riêng chữ "đ".
- **SwiftData đồng bộ CloudKit** không hỗ trợ `@Attribute(.unique)`; thuộc tính cần giá trị mặc định hoặc cho rỗng.
- **`Text(bien)`** với biến kiểu `String` không được dịch; chuỗi viết trực tiếp thì có. Hàm nhận chữ giao diện nên nhận `LocalizedStringResource`.

## Quy ước iOS

- Vùng chạm từ 44 × 44 điểm. Thanh tab 3–5 mục, không giấu việc chính sau nút ba gạch.
- Không chặn vuốt từ mép trái để về. Ẩn nút Back tự chế rất hay làm hỏng thao tác này; thử lại sau khi đổi.
- Chữ dùng kiểu có sẵn (`.body`, `.headline`) để tự phóng theo cỡ hệ thống. Thử ở mức lớn nhất: hàng ngang không vừa thì chuyển thành cột.
- Nút chỉ có biểu tượng vẫn cần chữ: `Button("Thêm", systemImage: "plus")`; muốn giấu chữ thì `.labelStyle(.iconOnly)`.
- Hỏi lại khi xóa: nút vai trò `.destructive` cộng nút hủy; nêu rõ thứ sẽ mất.
- Tắt chuyển động thì bỏ di chuyển lớn, giữ đổi mờ.

## Đa luồng Swift

Lỗi trình biên dịch về `Sendable` hay cách ly không chữa bằng `@unchecked Sendable` hoặc `nonisolated(unsafe)` cho qua. Hai cách đó chỉ tắt kiểm tra. Đưa trạng thái giao diện về `@MainActor`, việc nặng sang `actor` hoặc hàm chạy riêng, truyền giá trị thay vì đối tượng chung.

Việc bất đồng bộ của màn gắn vào `.task(id:)` để tự hủy khi rời màn hoặc đổi mã; bỏ qua lỗi hủy, đừng hiện nó như lỗi mạng.

## Đọc cảnh báo dựng

- Lỗi ký: đọc đúng nhóm, mã app và hồ sơ trước khi xóa chứng chỉ. Thu hồi chứng chỉ phân phối ảnh hưởng cả nhóm; hỏi chủ tài khoản.
- Số bản dựng lấy trong `Info.plist` của **tệp archive**, không từ bảng điều khiển:

  ```bash
  plutil -p "MyApp.xcarchive/Products/Applications/MyApp.app/Info.plist"
  ```

- Biểu tượng mặc định 1024 × 1024 **không có kênh alpha** (bản nền tối thì giữ trong suốt), kể cả khi mọi điểm ảnh đều đục: `sips -g hasAlpha icon.png` phải ra `no`.

## Web trên điện thoại cần giống app

Áp dụng cho PWA và web nhúng trong app.

1. `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">`. **Không** thêm `user-scalable=no` hay `maximum-scale=1`.
2. Chiều cao đầy màn: `100dvh`; phần không được nhảy khi thanh địa chỉ co lại: `100svh`.
3. Thanh dưới: `padding-bottom: max(12px, env(safe-area-inset-bottom))`. Thiếu `viewport-fit=cover` thì giá trị này luôn bằng 0.
4. Ô nhập từ 16 px, nếu không iOS tự phóng trang khi chạm.
5. Hiệu ứng di chuột bọc trong `@media (hover: hover) and (pointer: fine)`, nếu không nút bị "dính" màu sau khi chạm.
6. `touch-action: manipulation` cho nút; `overscroll-behavior: contain` cho vùng cuộn con; phản hồi ngay lúc chạm xuống bằng `:active`.
7. Thử trên máy thật: giả lập của trình duyệt trên máy tính không có thanh địa chỉ co giãn, bàn phím thật hay quán tính cuộn.
