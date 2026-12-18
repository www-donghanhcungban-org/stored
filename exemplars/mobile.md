<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Ứng dụng di động (5 mẫu)

Mẫu dự án mẫu và kiến trúc cho Android, iOS, Flutter, React Native. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## expo-haptics: một gói module native hoàn chỉnh (TS + Swift + Kotlin + web) (10/10)

**Là khuôn chuẩn cho:** Khuôn một gói Expo nhỏ trọn vẹn: API TypeScript, bản triển khai iOS/Android/web riêng, cấu hình module và test Android.

[liên kết](https://github.com/expo/expo/blob/e319bd26dfd5e0b30f94355f950ec1687580cc23/packages/expo-haptics/src/Haptics.ts) · `expo/expo` · license: MIT (LICENSE gốc repo đọc thật, bản quyền 650 Industries, Inc.) · ★ 54.154 (2026-12-18) · đọc mã tại `e319bd26`

Hồ sơ đầy đủ trong kho: [expo-expo](../13-dev-stack-devops/README.md#anhkysuai-expo-expo).

**Vì sao hay:**

- src/Haptics.ts (66 dòng): mỗi hàm kiểm `ExpoHaptics?.<fn>` và ném `UnavailabilityError('Haptics', 'notificationAsync')` khi thiếu native; hàm riêng Android thoát sớm nếu `Platform.OS !== 'android'`.
- ios/HapticsModule.swift (70 dòng) đánh dấu từng hàm `@MainActor` (3 lần) kèm chú thích vì generator phản hồi xúc giác phải chạy trên main thread; enum Swift có `toFeedbackType()` ánh xạ giá trị chuỗi từ JS.
- Android HapticsModule.kt (56 dòng) dùng `suspend` + `withContext(Dispatchers.IO)` cho rung, `Dispatchers.Main` cho view; rẽ nhánh theo SDK (VibratorManager từ S, VibrationEffect từ O).
- ExpoHaptics.web.ts (91 dòng) có bản web riêng: bảng mẫu rung (`[NotificationFeedbackType.Error]: [60, 100, 60, 100, 60]`) và fallback cho iOS Safari.
- HapticsModuleTest.kt (107 dòng) kiểm hợp đồng JS-native: giá trị enum đi qua biên giới đúng như JS gửi, mẫu rung từng loại, ánh xạ hằng số Android; expo-module.config.json (10 dòng) khai báo platforms [apple, android] và publication Maven.

**Học được:**

- Tách bề mặt TS khỏi triển khai native theo nền tảng; file `.web.ts` cho web.
- Luôn có đường lỗi rõ khi API không khả dụng thay vì im lặng.
- Gắn luồng thực thi đúng (main/IO) bằng chú thích ở khai báo hàm.
- Kiểm thử hợp đồng enum chuỗi giữa JS và native.

**Cách áp dụng:** Đọc src/Haptics.ts, rồi ios/HapticsModule.swift, android/.../HapticsModule.kt, cuối cùng HapticsModuleTest.kt. Dùng làm khuôn khi viết module native Expo nhỏ hoặc API đa nền tảng có fallback.

**Tránh/giới hạn:** Brief gợi ý expo-router hoặc expo-modules-core nhưng hai thư mục không có trong clone nông (ls-tree không thấy), nên chọn expo-haptics. Chưa đọc package.json/CHANGELOG, chưa chạy test. Macro `@ExpoModule`/`@JS` thuộc API v2 mới, có thể thay đổi. Logo/tên Expo là nhãn hiệu: không sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/expo-haptics/src/Haptics.ts`, `packages/expo-haptics/src/ExpoHaptics.web.ts`, `packages/expo-haptics/ios/HapticsModule.swift`, `packages/expo-haptics/android/src/main/java/expo/modules/haptics/HapticsModule.kt`, `packages/expo-haptics/android/src/test/java/expo/modules/haptics/HapticsModuleTest.kt`, `packages/expo-haptics/expo-module.config.json`.

## Android architecture-samples: ViewModel + Repository + fake test (10/10)

**Là khuôn chuẩn cho:** Khuôn kiến trúc Android với một luồng UiState trong ViewModel, Repository làm nguồn sự thật duy nhất và test đơn vị dùng fake dùng chung.

[liên kết](https://github.com/android/architecture-samples/blob/ee66e1526b84c026615df032c705842b7d2a521f/app/src/main/java/com/example/android/architecture/blueprints/todoapp/tasks/TasksViewModel.kt) · `android/architecture-samples` · license: Apache-2.0 (LICENSE) · ★ 45.931 (2026-12-18) · đọc mã tại `ee66e152`

**Vì sao hay:**

- TasksViewModel.kt: data class TasksUiState gộp items, isLoading, filter, userMessage; uiState là combine của nhiều flow rồi stateIn(started = WhileUiSubscribed, initialValue = TasksUiState(isLoading = true)).
- Bộ lọc được giữ trong SavedStateHandle nên sống qua việc tiến trình bị kill.
- DefaultTaskRepository.kt nhận dispatcher và scope qua Hilt (@DefaultDispatcher, @ApplicationScope) thay vì hard-code.
- shared-test/.../MainCoroutineRule.kt đặt Dispatchers.Main thành UnconfinedTestDispatcher() và resetMain khi xong; shared-test còn chứa FakeTaskRepository, FakeTaskDao, FakeNetworkDataSource dùng chung cho test đơn vị và instrumented.
- TasksViewModelTest.kt dùng FakeTaskRepository, ghi chú khi test cần StandardTestDispatcher để kiểm tra cờ loading.

**Học được:**

- Một UiState bất biến cho mỗi màn hình, biểu diễn trạng thái tải/lỗi bằng kiểu Async.
- Dependency (repository, dispatcher, scope) tiêm qua constructor để thay bằng fake khi test.
- Đặt fake và rule test dùng chung trong module riêng (shared-test).
- Giữ trạng thái UI cần khôi phục trong SavedStateHandle.

**Cách áp dụng:** Đọc TasksViewModel.kt, DefaultTaskRepository.kt, MainCoroutineRule.kt rồi TasksViewModelTest.kt. Áp dụng cho app Android dùng Compose + Hilt + Flow cần mô hình ViewModel nhất quán.

**Tránh/giới hạn:** Chỉ đọc, chưa build. Là mẫu minh hoạ nên đơn giản hơn app thực (một module app, không tách feature module; so nowinandroid). Font Open Sans và hình trong res/ là tài sản riêng, không sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `app/src/main/java/com/example/android/architecture/blueprints/todoapp/tasks/TasksViewModel.kt`, `app/src/main/java/com/example/android/architecture/blueprints/todoapp/data/DefaultTaskRepository.kt`, `app/src/test/java/com/example/android/architecture/blueprints/todoapp/tasks/TasksViewModelTest.kt`, `shared-test/src/main/java/com/example/android/architecture/blueprints/todoapp/MainCoroutineRule.kt`.

## Now in Android: convention plugin và chia module core/feature api-impl (10/10)

**Là khuôn chuẩn cho:** Khuôn cấu hình build Android nhất quán: build-logic có convention plugin cho từng loại module, module hóa core/feature tách api và impl.

[liên kết](https://github.com/android/nowinandroid/blob/2982e63cb691ad49cd009aab43dc206fee6699c2/build-logic/convention/build.gradle.kts) · `android/nowinandroid` · license: Apache-2.0 (LICENSE đọc thật) · ★ 22.216 (2026-12-18) · đọc mã tại `2982e63c`

Hồ sơ đầy đủ trong kho: [android-nowinandroid](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-android-nowinandroid).

**Vì sao hay:**

- settings.gradle.kts khai báo 17 module `:core:*` và 11 module `:feature:*` (cặp `api`/`impl` cho foryou, interests, bookmarks, topic, search; settings chỉ có `impl`), nạp build-logic bằng `includeBuild("build-logic")`.
- build-logic/convention/build.gradle.kts đăng ký 16 plugin qua `gradlePlugin { register(...) }`, ID lấy từ version catalog; bật `validatePlugins { enableStricterValidation = true; failOnWarning = true }` nên plugin build cũng bị lint nghiêm.
- AndroidFeatureImplConventionPlugin.kt gom luật chung của module feature: áp plugin library + hilt, tắt animation test, tự thêm `:core:ui`, `:core:designsystem` và thư viện lifecycle/navigation từ catalog: module feature chỉ còn khai báo phần riêng.
- settings.gradle.kts dùng `RepositoriesMode.FAIL_ON_PROJECT_REPOS` và giới hạn nhóm repo google bằng regex: nguồn phụ thuộc kiểm soát tại một chỗ; có kiểm JDK 17 với thông báo lỗi rõ ràng.
- AGENTS.md của repo ghi lệnh build/test/spotless/screenshot cụ thể.

**Học được:**

- Đưa mọi cấu hình lặp lại vào convention plugin; module con chỉ `plugins { id(...) }`.
- Tách api khỏi impl ở feature để module khác chỉ phụ thuộc hợp đồng.
- Khóa nguồn repository ở settings và dùng version catalog làm nguồn phiên bản duy nhất.
- Bật kiểm nghiêm cho chính mã build (failOnWarning).

**Cách áp dụng:** Đọc settings.gradle.kts, rồi build-logic/convention/build.gradle.kts, rồi một plugin (AndroidFeatureImplConventionPlugin.kt). Áp dụng khi dự án Gradle/Android nhiều module bắt đầu lặp cấu hình; ý tưởng cũng chuyển được sang monorepo khác.

**Tránh/giới hạn:** AGENTS.md nói dùng Navigation 2 trong khi plugin feature phụ thuộc `androidx.navigation3.runtime`: tài liệu lệch mã, đừng tin README/AGENTS thay cho Gradle. Không chạy build. Tên dự án, nội dung tin và asset thuộc Google: không sao chép.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `settings.gradle.kts`, `build-logic/convention/build.gradle.kts`, `build-logic/convention/src/main/kotlin/AndroidFeatureImplConventionPlugin.kt`, `AGENTS.md`.

## flutter/samples compass_app: MVVM phân lớp, repository local/remote (9/10)

**Là khuôn chuẩn cho:** Khuôn ứng dụng Flutter phân lớp UI, domain, data với hai bộ cấu hình phụ thuộc (remote và local) và fake dùng chung cho test.

[liên kết](https://github.com/flutter/samples/blob/6e54d9000b5d39be3e29c4938a248da570579347/compass_app/app/lib/config/dependencies.dart) · `flutter/samples` · license: BSD-3-Clause (LICENSE đọc được: 'Copyright 2014 The Chromium Authors', ba điều khoản, tên Google không được dùng để quảng bá; sau dòng 29 còn các phần license bên thứ ba chưa đọc hết; GitHub API ghi NOASSERTION) · ★ 19.299 (2026-12-18) · đọc mã tại `6e54d900`

Hồ sơ đầy đủ trong kho: [flutter-samples](../06-ui-ux-design/README.md#ch-flutter-samples).

**Vì sao hay:**

- lib/config/dependencies.dart có hai getter providersRemote và providersLocal: cùng các interface repository, đổi nguồn dữ liệu chỉ bằng đổi danh sách provider; phần chung gom ở \_sharedProviders.
- booking\_repository.dart là abstract class mỏng, mọi hàm trả Future<Result<...>> nên lỗi là giá trị chứ không phải exception.
- results\_viewmodel.dart: ViewModel mở rộng ChangeNotifier, thao tác bọc trong Command0/Command1, kết quả xử lý bằng switch trên Ok/Error và ghi log.
- test/ui/results/results\_viewmodel\_test.dart dựng ViewModel với FakeDestinationRepository và FakeItineraryConfigRepository trong thư mục testing/fakes/ dùng chung.

**Học được:**

- Chia thư mục theo lớp (ui, domain, data) và theo tính năng bên trong ui.
- Khai báo interface repository, có bản local (dữ liệu tĩnh) và remote để chạy được khi chưa có server.
- Dùng kiểu Result thay exception cho lỗi dự đoán được.
- Đặt fake trong thư mục testing/ riêng, nối vào test qua constructor.

**Cách áp dụng:** Đọc dependencies.dart, một cặp repository (booking\_repository.dart), results\_viewmodel.dart rồi test tương ứng. Dùng khi khởi tạo app Flutter cỡ vừa cần kiến trúc theo hướng dẫn chính thức.

**Tránh/giới hạn:** Chỉ đọc, chưa chạy. flutter/samples là kho nhiều mẫu; đã chọn thư mục compass\_app. Mã sinh .freezed.dart/.g.dart không phải mẫu. Ảnh và dữ liệu mẫu địa điểm không sao chép. Test results\_viewmodel\_test.dart chỉ kiểm tra một khẳng định.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `compass_app/app/lib/config/dependencies.dart`, `compass_app/app/lib/data/repositories/booking/booking_repository.dart`, `compass_app/app/lib/ui/results/view_models/results_viewmodel.dart`, `compass_app/app/test/ui/results/results_viewmodel_test.dart`.

## Swift Composable Architecture: reducer + TestStore (ví dụ Todos) (9/10)

**Là khuôn chuẩn cho:** Khuôn app iOS với state/action tường minh, side effect trả về từ reducer và test từng bước có kiểm soát đồng hồ, UUID.

[liên kết](https://github.com/pointfreeco/swift-composable-architecture/blob/9db61edba738d2b8bb5ab80d2f7c6f6c3d75ed9b/Examples/Todos/Todos/Todos.swift) · `pointfreeco/swift-composable-architecture` · license: MIT (LICENSE: Copyright 2020 Point-Free, Inc.) · ★ 15.048 (2026-12-18) · đọc mã tại `9db61edb`

**Vì sao hay:**

- Examples/Todos/Todos/Todos.swift: @Reducer struct có State, enum Action và body ghép BindingReducer, Reduce và forEach cho từng Todo con.
- Side effect là giá trị trả về (.run) và huỷ được: gán cancellable(id: CancelID.todoCompletion, cancelInFlight: true) cho việc sắp xếp trễ 1 giây.
- Thời gian và UUID đi qua @Dependency (continuousClock, uuid) nên test thay thế được.
- TodosTests.swift: TestStore khai báo trạng thái sau mỗi send trong closure; uuid = .incrementing và TestClock() làm kết quả tất định (UUID(0), UUID(1)).
- Todo.swift (reducer con) chỉ khoảng 20 dòng cho phần logic, đơn vị nhỏ để ghép.

**Học được:**

- Mô hình hoá màn hình thành State + Action + Reducer, mọi thay đổi trạng thái đi qua reducer.
- Tách side effect khỏi logic: trả effect từ reducer, đặt ID để huỷ.
- Lấy thời gian/UUID/mạng qua dependency có thể thay trong test.
- Test theo kiểu 'mỗi action kèm trạng thái mong đợi'.

**Cách áp dụng:** Đọc Todos.swift, Todo.swift rồi TodosTests.swift. Dùng cho app SwiftUI cần luồng dữ liệu một chiều và test chặt; học cách đặt dependency và test.

**Tránh/giới hạn:** Chỉ đọc, chưa build. Phụ thuộc thư viện riêng (macros, swift-dependencies), chi phí học cao so với app đơn giản. Icon trong Examples/Todos là tài sản app, không sao chép. Chưa đọc Sources/ của thư viện lõi (chỉ phần ví dụ).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `Examples/Todos/Todos/Todos.swift`, `Examples/Todos/Todos/Todo.swift`, `Examples/Todos/TodosTests/TodosTests.swift`.
