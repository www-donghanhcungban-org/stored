# Nguồn đã tổng hợp

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật, không có máy iOS hay Android để thử; `scripts/can_16kb.py` mới chạy với tệp tự tạo, chưa chạy với APK thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [expo/skills](https://github.com/expo/skills) `759923e` | eas-app-stores (testflight, play-store, ios-app-store, native-ios), eas-update, eas-update-insights, expo-upgrade, expo-dev-client, expo-data-fetching, expo-project-structure | MIT (650 Industries) | Thang trạng thái, nộp theo mã, `.easignore`, thứ tự gỡ OTA, mốc SDK |
| [callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills) `59e9d17` | react-native-best-practices (danh sách, bộ nhớ, đo khởi động, dung lượng, 16 KB), upgrading-react-native | MIT | Vòng đo, mở nguội, căn 16 KB, FlashList v2 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) `18e8440` | react-native-skills (nhiều tệp `rules/`) | MIT (khai ở README và frontmatter, không có tệp LICENSE) | Sập vì `&&`, ô tái dùng, native stack, monorepo |
| [android/skills](https://github.com/android/skills) `c3391a1` | edge-to-edge, navigation-3, navigation-event, anr-audit-and-fix, r8-analyzer, jetpack-compose-performance, play-policy-insights, android-permissions-security | Apache-2.0 | Đệm và bàn phím, chứng minh ANR, luật R8, chính sách Play |
| [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) `f2920b6` | swiftui-pro và `references/` (api, data, navigation, design, performance, swift, accessibility) | MIT (Paul Hudson) | API hiện hành, danh tính trong danh sách, lỗi chạy sai không báo |
| [ehmo/platform-design-skills](https://github.com/ehmo/platform-design-skills) `571fd52` | skills/ios, skills/android | MIT | Quy ước chạm, tab, Back |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) `3ee2f06` | mobile-native | MIT | Web trên điện thoại |

Chỗ nguồn nói khác nhau và cách chọn:

- **Thanh tab SwiftUI:** ehmo còn ví dụ `.tabItem`, `foregroundColor`; twostraws coi là cũ. Theo twostraws vì có ghi phiên bản, và giữ mã cũ khi dự án hỗ trợ iOS cũ.
- **Memo trong danh sách React Native:** Vercel khuyên memo và truyền giá trị đơn từ đầu; callstack khuyên đo trước. Theo callstack; phần trạng thái trong ô tái dùng thì áp ngay vì là lỗi sai dữ liệu, không phải chậm.
- **Lên từng bản SDK hay nhảy:** luật chung là từng bản; riêng SDK 56, expo khuyên bỏ qua. Ghi thành ngoại lệ.
- **Cách gọi Expo CLI:** repo của Expo yêu cầu agent dùng `npx --yes @expo/agent-cli@latest`, README của chính họ và tài liệu dùng `npx expo`. Trang này dùng `npx expo` cho lệnh hằng ngày vì ai cũng chạy được, và agent CLI cho riêng `status`.
- **Kiểm 16 KB:** callstack chỉ dùng `zipalign`, kiểm vị trí trong gói. Script của kho đọc thêm đầu ELF (LOAD, GNU_RELRO) theo [trang của Android](https://developer.android.com/guide/practices/page-sizes) vì ba lỗi có cách chữa khác nhau.
- **Ngăn xếp điều hướng:** Vercel khuyên `@react-navigation/native-stack`; expo cấm import thẳng `@react-navigation/*` khi dùng expo-router từ SDK 56. Theo expo cho dự án expo-router, theo Vercel cho dự án khác.

Chưa xác minh: hạn mức TestFlight, bảng chia đợt và danh sách quyền lấy qua repo trên, không mở lại trang của Apple và Google hôm nay. Mức dừng "một nửa ngưỡng Play" là đề xuất.

Đã đối chiếu trang chính thức ngày 27/12/2026: hạn 16 KB, ngưỡng Android vitals, Contact Picker, yêu cầu SDK của App Store, và lệnh `update:rollback` theo README của [eas-cli](https://github.com/expo/eas-cli/blob/main/packages/eas-cli/README.md) (repo expo/skills không nhắc lệnh này).

Trang nền: [app di động theo 11 loại việc](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/01-mobile-chi-tiet.md), gồm cả thông báo đẩy, ngoại tuyến và kiểm thử trên máy mà skill này chỉ nhắc ngắn.
