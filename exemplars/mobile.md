<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Ứng dụng di động (13 mẫu)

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

## react-navigation: bộ kiểm tra kiểu (type test) cho API điều hướng (10/10)

**Là khuôn chuẩn cho:** Cách kiểm thử kiểu TypeScript của thư viện có API suy luận kiểu phức tạp: file .check.tsx biên dịch bằng tsc, dùng expectTypeOf và @ts-expect-error, chạy ở nhiều cấu hình.

[liên kết](https://github.com/react-navigation/react-navigation/tree/238ae95ab5807f068672212e3683a4c7b6ff56bf/example/__typechecks__) · `react-navigation/react-navigation` · license: MIT (LICENSE của từng gói trong packages/*, Copyright 2017 React Navigation Contributors) · ★ 24.543 (2026-12-18) · đọc mã tại `238ae95a`

Hồ sơ đầy đủ trong kho: [react-navigation-react-navigation](../13-dev-stack-devops/README.md#anhkysuai-react-navigation-react-navigation).

**Vì sao hay:**

- example/\_\_typechecks\_\_ có common.check.tsx (2137 dòng) và static.check.tsx (3532 dòng) cùng hai project standalone (static, dynamic); các file chỉ cần tsc biên dịch, không chạy runtime.
- static.check.tsx dùng expectTypeOf(...).toEqualTypeOf<'stack'>() (190 lần xuất hiện) cho kiểu đúng và // @ts-expect-error cho cách dùng sai, kiểm cả hai chiều hợp đồng.
- package.json tách bốn script: typecheck, typecheck:standalone:static, typecheck:standalone:dynamic, typecheck:declarations (emit .d.ts ra /tmp); lefthook.yml chạy cả bốn ở pre-commit và ci.yml chạy chúng trong một bước parallel.
- Có kiểm với nhiều thư viện schema (zod, valibot, arktype) được import trong static.check.tsx để chứng minh suy luận params tương thích.

**Học được:**

- Với thư viện giàu kiểu, coi type test là test hạng nhất: file .check.tsx do tsc biên dịch, assert bằng expect-type và @ts-expect-error.
- Tách project tsconfig theo cách người dùng dùng thật (cấu hình tĩnh và động) và kiểm cả .d.ts sinh ra.
- Đặt các lệnh typecheck cả ở pre-commit và CI để không lệch.

**Cách áp dụng:** Đọc package.json (mục scripts), lefthook.yml, một đoạn đầu example/\_\_typechecks\_\_/static.check.tsx và .github/workflows/ci.yml job lint. Áp dụng cho thư viện có API generic nặng (router, form, state, ORM).

**Tránh/giới hạn:** File lớn, chỉ đọc đầu và các đoạn có @ts-expect-error; chưa đọc nội dung hai project standalone. Cần TypeScript và expect-type theo phiên bản repo.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `example/__typechecks__/static.check.tsx`, `package.json`, `lefthook.yml`, `.github/workflows/ci.yml`, `packages/routers/LICENSE`.

## react-navigation: e2e di động bằng Maestro, chạy lại trên web bằng Playwright (10/10)

**Là khuôn chuẩn cho:** Một bộ kịch bản e2e viết một lần bằng YAML Maestro, chạy trên iOS, Android và (qua trình thông dịch Playwright) trên web.

[liên kết](https://github.com/react-navigation/react-navigation/tree/238ae95ab5807f068672212e3683a4c7b6ff56bf/example/e2e) · `react-navigation/react-navigation` · license: MIT (LICENSE của từng gói trong packages/*, Copyright 2017 React Navigation Contributors; gốc repo không có LICENSE riêng) · ★ 24.543 (2026-12-18) · đọc mã tại `238ae95a`

Hồ sơ đầy đủ trong kho: [react-navigation-react-navigation](../13-dev-stack-devops/README.md#anhkysuai-react-navigation-react-navigation).

**Vì sao hay:**

- example/e2e/maestro có 39 file YAML luồng (auth-flow.yml, bottom-tabs.yml, loaders.yml...); mỗi luồng mở app bằng deep link qua launch.yml chung (stopApp, retry 3 lần, extendedWaitUntil 60000 ms).
- tests/maestro.test.ts đọc chính các file YAML đó bằng parseAllDocuments rồi dịch từng lệnh (runFlow, tapOn, assertVisible) sang thao tác Playwright, nên một nguồn kịch bản cho cả ba nền; lỗi in ra bước hỏng dạng JSON.
- e2e-ios.yml tách job build-ios và e2e-ios: build một lần Debug, cache theo vân tay (expo-updates fingerprint:generate), tải artefact .app.tgz rồi boot simulator; timeout 60 phút và concurrency cancel-in-progress ở cả hai job.
- Lịch chạy hằng đêm (cron 0 4 \* \* \*) cài react-native-screens@nightly để bắt hồi quy từ phụ thuộc trước khi người dùng gặp.

**Học được:**

- Viết luồng e2e dạng khai báo (Maestro) dùng chung launch flow và biến (APP\_ID, LINK, TEXT) thay vì sao chép bước mở app.
- Nếu có bản web, thông dịch cùng kịch bản sang Playwright để một luồng kiểm cả ba nền.
- Cache bản build theo vân tay native (không theo SHA commit) và tách job build khỏi job chạy test.
- Chạy nightly với phụ thuộc bản nightly để phát hiện sớm.

**Cách áp dụng:** Đọc example/e2e/launch.yml, một luồng như maestro/auth-flow.yml, tests/maestro.test.ts, rồi .github/workflows/e2e-ios.yml. Dùng cho app RN/Expo cần e2e đa nền với chi phí bảo trì thấp.

**Tránh/giới hạn:** Trình thông dịch Maestro sang Playwright chỉ hỗ trợ tập lệnh nhỏ do repo tự chọn, chưa đối chiếu với toàn bộ cú pháp Maestro. Runner macOS và Xcode 26.x ghim phiên bản tại thời điểm này, không chép số. Chưa chạy.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `example/e2e/launch.yml`, `example/e2e/maestro/auth-flow.yml`, `example/e2e/tests/maestro.test.ts`, `.github/workflows/e2e-ios.yml`, `packages/routers/LICENSE`.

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

## react-native-reanimated: AGENTS.md cho monorepo JS + C++ + Kotlin + ObjC++ (9/10)

**Là khuôn chuẩn cho:** File chỉ dẫn agent cho monorepo thư viện React Native có mã native: chỉ ghi sự thật hay bị khám phá lại, chỉ vào điểm nối JS-C++, lệnh chuẩn và checklist thay đổi chéo tầng.

[liên kết](https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/AGENTS.md) · `software-mansion/react-native-reanimated` · license: MIT (The MIT License, Copyright 2016 Software Mansion) · ★ 11.149 (2026-12-18) · đọc mã tại `726ddce5`

**Vì sao hay:**

- Mở đầu nói rõ phạm vi: chỉ là sự thật đúng trên nhánh main mà agent hay tự mò lại mỗi phiên, và phải sửa file này trong cùng PR làm nó lỗi thời; toàn file 137 dòng, CLAUDE.md chỉ có một dòng @AGENTS.md.
- Các mục 'Where to look' không mô tả chung chung mà nêu điểm nối cụ thể: giao diện JS-C++ không phải TurboModule spec mà là globalThis.\_\_reanimatedModuleProxy, cài ở ReanimatedModuleProxy::toOptimizedObject, kèm tên file TS đối ứng.
- Luật cứng được gắn với script cưỡng chế: native code chỉ được include một header worklets (<worklets/Compat/StableApi.h>) và validate-worklets-includes.sh kiểm; mock.ts phải khớp index.ts qua yarn validate-mock.
- Mục Cross-cutting change checklist cho thứ tự sửa khi thêm binding native (Common/cpp, android cpp, Kotlin, apple, rồi src TS) và yêu cầu mảnh changelog cho mọi thay đổi gói, có lệnh changelog:add.

**Học được:**

- Chỉ viết vào AGENTS.md điều agent không suy ra được từ mã: điểm nối giữa các tầng, cờ build, lệnh chuẩn, cái bẫy (ví dụ đừng sửa tay artefact đã commit như plugin/index.js).
- Mỗi luật nên có tên script hoặc đường dẫn kiểm tra nó, để vi phạm bị CI bắt thay vì dựa vào lời dặn.
- Thêm mục 'Fresh checkout or worktree' liệt kê bước dựng lại môi trường theo thứ tự (yarn, build-packages, pod install, reset cache Metro).
- Ghi rõ lệnh nào dùng cho gói nào (yarn workspace <pkg> type:check/lint/test) và cấm công cụ khác (không npm/npx/pnpm).

**Cách áp dụng:** Đọc AGENTS.md trước, rồi CLAUDE.md để xem cách chỉ một dòng. Khi viết AGENTS.md cho monorepo đa ngôn ngữ (RN, Flutter plugin, KMP), bắt chước cấu trúc: Tooling, Layout, How the pieces link, Where to look theo gói, Commands, Tests, Checklist.

**Tránh/giới hạn:** Nhiều chi tiết gắn riêng với phiên bản RN 0.87-0.89 và Worklets, sẽ lỗi thời nhanh; không sao chép số phiên bản, tên skill nội bộ (.agents/skills) hay tên workflow. Chưa chạy lệnh nào trong file để kiểm.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `packages/react-native-reanimated/jest/resolver.js`, `LICENSE`.

## react-native-reanimated: mảnh changelog theo PR có kiểm CI (9/10)

**Là khuôn chuẩn cho:** Khuôn changelog bằng mảnh file: mỗi PR thêm một file <slug>.<loại>.md một câu, script phát hành gộp vào CHANGELOG.md, CI chặn PR thiếu mảnh.

[liên kết](https://github.com/software-mansion/react-native-reanimated/tree/726ddce52fdb28327ab5b80df47d07df5296784b/packages/react-native-reanimated/changelog) · `software-mansion/react-native-reanimated` · license: MIT (The MIT License, Copyright 2016 Software Mansion) · ★ 11.149 (2026-12-18) · đọc mã tại `726ddce5`

**Vì sao hay:**

- changelog/README.md định dạng chặt: tên file <slug>.<type>.md, type là breaking|feature|fix|other, nội dung một câu, không ghi link PR hay tác giả vì script đọc từ merge commit.
- Có lệnh một dòng changelog:add (--type, --message) nên agent và người cùng tạo đúng khuôn; mảnh mẫu animated-props-null-children.fix.md đúng một câu.
- workflow changelog-check.yml chạy scripts/changelog/check.mts với SHA base và head của PR, in danh sách vấn đề và chỉ cách sửa; findProblems nhận readFile và danh sách thay đổi qua tham số nên test được mà không cần git.
- AGENTS.md dặn không sửa CHANGELOG.md tay vì changelog:squash điền khi phát hành, tránh xung đột hợp nhất giữa các PR.

**Học được:**

- Thay vì mọi PR sửa chung một CHANGELOG.md (hay xung đột), mỗi PR thêm file riêng và gộp lúc phát hành.
- Kiểm bằng CI: PR đụng vào gói thì phải có mảnh tương ứng, và kiểm cú pháp tên/loại.
- Thiết kế hàm kiểm thuần (nhận thay đổi + hàm đọc file) để viết test cho chính trình kiểm.
- Cung cấp lệnh tạo mảnh có prompt hoặc cờ để agent không viết tay sai định dạng.

**Cách áp dụng:** Đọc changelog/README.md, rồi scripts/changelog/check.mts và workflow changelog-check.yml. Dùng khi dự án monorepo nhiều gói (npm, pub, Gradle) bị xung đột CHANGELOG.

**Tránh/giới hạn:** Nhánh stable cũ dùng bố cục cũ và check luôn đỏ, tài liệu của repo tự thừa nhận; chưa đọc fragments.mts. Không sao chép logic nhận diện gói gắn với đường dẫn của repo.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/react-native-reanimated/changelog/README.md`, `packages/react-native-reanimated/changelog/animated-props-null-children.fix.md`, `scripts/changelog/check.mts`, `.github/workflows/changelog-check.yml`, `AGENTS.md`.

## react-native-reanimated: test chạy trên thiết bị (ReJest) cho hoạt ảnh (9/10)

**Là khuôn chuẩn cho:** Chiến lược test cho thư viện native/hoạt ảnh RN: Jest trên máy cho logic, test chạy trên thiết bị thật với đồng hồ giả để kiểm hoạt ảnh và rò rỉ.

[liên kết](https://github.com/software-mansion/react-native-reanimated/tree/726ddce52fdb28327ab5b80df47d07df5296784b/apps/common-app/runtime-tests/ReJest) · `software-mansion/react-native-reanimated` · license: MIT (The MIT License, Copyright 2016 Software Mansion) · ★ 11.149 (2026-12-18) · đọc mã tại `726ddce5`

**Vì sao hay:**

- AGENTS.md mục Tests tách ba tầng: Jest có bốn project (native, ios, android, web), type test tstyche (\_\_typetests\_\_/\*.tst.ts), và runtime test trên thiết bị với harness ReJest riêng.
- Resolver Jest ép dùng biến thể web cho danh sách WEB\_ONLY\_IN\_JEST (useAnimatedStyle, mutables...); AGENTS.md cảnh báo thẳng rằng project native xanh không chứng minh file .native.ts đã chạy: biết giới hạn của chính bộ test.
- RuntimeTestsApi.ts có mockAnimationTimer, advanceAnimationTimer, unmockAnimationTimer để điều khiển đồng hồ hoạt ảnh và waitForNotification làm mẫu 'chờ hoạt ảnh xong' thay vì sleep.
- Có kiểm tra bất biến phụ: isolationCheck.ts tính thêm một lỗi nếu Reanimated bị nạp trong lượt chạy chỉ-Worklets; registriesLeakCheck.ts đọc \_registriesLeakCheck() và báo registry rò rỉ.

**Học được:**

- Với code native và hoạt ảnh, đừng chỉ mock: có tầng test chạy trên simulator/emulator, hiển thị kết quả về runner qua WebSocket, với đồng hồ giả điều khiển được.
- Thêm 'self-tests' cho harness và bản --full cho nightly so với bản rút gọn cho PR, để PR nhanh còn nightly bao phủ đủ.
- Viết thẳng vào tài liệu agent những điểm test dễ cho kết quả sai (resolver ép web, assertion chỉ trong \_\_DEV\_\_ chỉ hỏng ở Release nightly).
- Thêm kiểm tra cô lập/rò rỉ như một test riêng cộng vào tổng số lỗi.

**Cách áp dụng:** Đọc AGENTS.md mục Tests, rồi RuntimeTestsApi.ts, isolationCheck.ts, registriesLeakCheck.ts, jest/resolver.js. Bắt chước khi cần kiểm hoạt ảnh hoặc module native của thư viện RN/Flutter: tách tầng test và dùng đồng hồ giả có kiểm soát.

**Tránh/giới hạn:** Cần build native và simulator, tốn nhiều giờ CI; chưa chạy thử trong phiên này. Không sao chép mã ReJest nguyên khối, nó gắn với kiến trúc Fabric/worklet runtime của dự án.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `packages/react-native-reanimated/jest/resolver.js`, `apps/common-app/runtime-tests/ReJest/RuntimeTestsApi.ts`, `apps/common-app/runtime-tests/ReJest/utils/isolationCheck.ts`, `apps/common-app/runtime-tests/ReJest/utils/registriesLeakCheck.ts`.

## riverpod: baseline kiểu 'ratchet' (untested.txt, issues.yaml) và luật mỗi lib có test (9/10)

**Là khuôn chuẩn cho:** Cách thêm luật chất lượng mới vào codebase cũ mà không bắt sửa hết ngay: file baseline chỉ được thu nhỏ, CI cưỡng chế phần còn lại.

[liên kết](https://github.com/rrousselGit/riverpod/tree/343da1efa58ea02b8fdab91e758c092130bb8cc2/baselines) · `rrousselGit/riverpod` · license: MIT (LICENSE: Copyright 2020 Remi Rousselet) · ★ 7.444 (2026-12-18) · đọc mã tại `343da1ef`

**Vì sao hay:**

- baselines/untested.txt (59 dòng) liệt kê file lib chưa có test lúc luật bắt đầu, ghi 'Do not add to this list'; tested.sh lỗi nếu file đã có test mà vẫn còn trong danh sách, nên danh sách chỉ giảm.
- baselines/issues.yaml yêu cầu mỗi // ignore và TODO phải kèm link issue GitHub còn mở (ví dụ TODO(https://github.com/rrousselGit/riverpod/issues/123)); hết hạn khi issue đóng; số ngoại lệ theo file chỉ được hạ.
- CONTRIBUTING.md quy ước ánh xạ lib/\*\*/x.dart sang test/\*\*/x\_test.dart, kiểm cả khi lib đổi mà test không đổi (trừ thay đổi chỉ chú thích hoặc khoảng trắng); file chỉ chứa directive, file sinh và example được miễn.
- tests\_on\_base.sh (254 dòng) chạy test mới của PR trên lib của nhánh đích và báo test nào vẫn qua, nghĩa là có thể chưa bắt được lỗi; bước đăng bình luận tách sang workflow tests\_on\_base\_comment.yml có quyền ghi nhưng không chạy mã PR.

**Học được:**

- Thêm luật mới kèm baseline chỉ giảm (ratchet) thay vì tắt luật hoặc sửa hàng loạt.
- Buộc mỗi ngoại lệ lint hoặc TODO trỏ tới issue mở, và hỏng khi issue đóng.
- Kiểm test thật sự bắt lỗi: chạy test mới của PR trên mã gốc, test nào vẫn qua thì cảnh báo.
- Tách workflow upload báo cáo (không quyền ghi) khỏi workflow bình luận (quyền ghi, không chạy mã PR) để an toàn với PR từ fork.

**Cách áp dụng:** Đọc baselines/untested.txt và đầu baselines/issues.yaml, scripts/tested.sh, scripts/tests\_on\_base.sh, rồi hai workflow tests\_on\_base\*.yml. Dùng khi áp một cổng mới vào repo có nợ kỹ thuật.

**Tránh/giới hạn:** Phụ thuộc cấu trúc packages/\*/lib và test; script dài bằng bash, chưa chạy. Phần phân tích diff trong tested.sh chỉ đọc sơ, chưa kiểm hết ca biên.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `baselines/untested.txt`, `baselines/issues.yaml`, `scripts/tested.sh`, `scripts/tests_on_base.sh`, `.github/workflows/tests_on_base.yml`, `.github/workflows/tests_on_base_comment.yml`, `CONTRIBUTING.md`.

## riverpod: scripts/check.sh là cổng duy nhất cho local và CI (monorepo Dart/Flutter) (9/10)

**Là khuôn chuẩn cho:** Khuôn CI: mọi kiểm tra nằm trong một script chạy được ở máy dev, workflow chỉ chọn bước và chia máy; có kiểm thử đột biến theo shard.

[liên kết](https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/scripts/check.sh) · `rrousselGit/riverpod` · license: MIT (LICENSE: Copyright 2020 Remi Rousselet) · ★ 7.444 (2026-12-18) · đọc mã tại `343da1ef`

**Vì sao hay:**

- ci.yml mở đầu bằng chú thích rằng mọi check nằm trong scripts/check.sh, job chỉ chọn bước và chia máy; mỗi step là một lệnh như scripts/check.sh format analyze legacy issues links để người dùng chạy lại cục bộ.
- check.sh (201 dòng) liệt kê các bước: graph, generate, snippets, format, analyze, test, changelog, tested, legacy, issues, links, mutation; các bước đầu chạy tuần tự vì bước sau đọc đầu ra, phần còn lại chạy song song, mỗi lỗi in kèm lệnh chạy lại.
- Test đột biến chạy theo shard: 4 phần cho PR (chỉ dòng đổi, --base) và 20 phần cho lần chạy hằng ngày (--mutate-all); job mutation gộp kết quả; baselines/mutation.yaml cập nhật qua PR tự động.
- Job tested chỉ chạy trên pull\_request kèm chú thích lý do (admin có thể merge PR không qua được kiểm này nên push sẽ lỗi lại); BASE tính khác giữa PR (HEAD^1) và push (github.event.before).

**Học được:**

- Một script điều phối cho mọi kiểm tra, CI chỉ gọi nó; mỗi lỗi in lệnh tái hiện chính xác.
- Chia mutation testing: PR chỉ đột biến dòng đã đổi, lịch hằng ngày chạy toàn bộ và cập nhật baseline.
- Ghi chú trong workflow những gotcha (fetch-depth '0' là chuỗi vì số 0 là falsy trong biểu thức).
- Kiểm cả tài liệu: snippet Dart trong docs được trích ra và phân tích như mã thường.

**Cách áp dụng:** Đọc đầu scripts/check.sh, rồi .github/workflows/ci.yml, rồi mục Working on packages của CONTRIBUTING.md. Dùng cho monorepo nhiều gói (Dart, JS, Kotlin) cần CI tái hiện được cục bộ.

**Tránh/giới hạn:** Phụ thuộc Flutter channel master và nhiều script nội bộ (scripts/lib) chưa đọc; không chạy được trong phiên này. Mutation testing 4-20 shard tốn tài nguyên, không hợp dự án nhỏ.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `scripts/check.sh`, `.github/workflows/ci.yml`, `CONTRIBUTING.md`, `LICENSE`.

## react-navigation: AI_POLICY.md cho đóng góp có AI hỗ trợ (7/10)

**Là khuôn chuẩn cho:** Chính sách ngắn cho dự án mã nguồn mở về đóng góp có AI: phải khai báo, người viết phải hiểu mã, văn bản do người viết.

[liên kết](https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/AI_POLICY.md) · `react-navigation/react-navigation` · license: MIT (LICENSE của từng gói trong packages/*; gốc repo không có LICENSE riêng) · ★ 24.543 (2026-12-18) · đọc tài liệu tại `238ae95a`

Hồ sơ đầy đủ trong kho: [react-navigation-react-navigation](../13-dev-stack-devops/README.md#anhkysuai-react-navigation-react-navigation).

**Vì sao hay:**

- AI\_POLICY.md gồm đúng ba quy tắc đánh số, mỗi quy tắc đo được: khai tên công cụ và mức độ AI hỗ trợ; tác giả giải thích và biện minh được mọi thay đổi; mô tả issue/PR/bình luận phải do người viết.
- Nêu lý do thực dụng: nội dung AI dài dòng, lặp, tạo gánh nặng cho người review; nêu hậu quả rõ (đóng PR, lặp lại thì chặn).
- Đứng cùng PULL\_REQUEST\_TEMPLATE.md, check-pull-request.yml và triage.yml trong .github nên chính sách gắn vào quy trình review thật (chỉ đọc tên file, chưa đọc nội dung các workflow này).

**Học được:**

- Viết chính sách AI ngắn, có ba điều khoản kiểm được và hậu quả.
- Cho phép dùng AI nhưng đặt trách nhiệm ở người: hiểu mã, tự viết mô tả.
- Đặt file ở gốc repo để người đóng góp và agent đều thấy.

**Cách áp dụng:** Đọc AI\_POLICY.md (một trang) rồi chép cấu trúc ba điều khoản cho dự án mã nguồn mở nhận PR từ bên ngoài, điều chỉnh hậu quả theo văn hoá dự án.

**Tránh/giới hạn:** Chỉ là chính sách văn bản, không có cưỡng chế tự động đã đọc thấy; mẫu nhỏ nên chất lượng chỉ ở mức đọc tài liệu. Phải viết lại bằng lời của mình, không chép nguyên văn.

Điểm: nổi tiếng 3/3 · chất lượng 1/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `AI_POLICY.md`, `packages/routers/LICENSE`.
