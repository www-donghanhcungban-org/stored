<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Ứng dụng di động (18 mẫu)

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

Nguồn ghim: [packages/expo-haptics/src/Haptics.ts](<https://github.com/expo/expo/blob/e319bd26dfd5e0b30f94355f950ec1687580cc23/packages/expo-haptics/src/Haptics.ts>), [packages/expo-haptics/src/ExpoHaptics.web.ts](<https://github.com/expo/expo/blob/e319bd26dfd5e0b30f94355f950ec1687580cc23/packages/expo-haptics/src/ExpoHaptics.web.ts>), [packages/expo-haptics/ios/HapticsModule.swift](<https://github.com/expo/expo/blob/e319bd26dfd5e0b30f94355f950ec1687580cc23/packages/expo-haptics/ios/HapticsModule.swift>), [packages/expo-haptics/android/src/main/java/expo/modules/haptics/HapticsModule.kt](<https://github.com/expo/expo/blob/e319bd26dfd5e0b30f94355f950ec1687580cc23/packages/expo-haptics/android/src/main/java/expo/modules/haptics/HapticsModule.kt>), [packages/expo-haptics/android/src/test/java/expo/modules/haptics/HapticsModuleTest.kt](<https://github.com/expo/expo/blob/e319bd26dfd5e0b30f94355f950ec1687580cc23/packages/expo-haptics/android/src/test/java/expo/modules/haptics/HapticsModuleTest.kt>), [packages/expo-haptics/expo-module.config.json](<https://github.com/expo/expo/blob/e319bd26dfd5e0b30f94355f950ec1687580cc23/packages/expo-haptics/expo-module.config.json>).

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

Nguồn ghim: [app/src/main/java/com/example/android/architecture/blueprints/todoapp/tasks/TasksViewModel.kt](<https://github.com/android/architecture-samples/blob/ee66e1526b84c026615df032c705842b7d2a521f/app/src/main/java/com/example/android/architecture/blueprints/todoapp/tasks/TasksViewModel.kt>), [app/src/main/java/com/example/android/architecture/blueprints/todoapp/data/DefaultTaskRepository.kt](<https://github.com/android/architecture-samples/blob/ee66e1526b84c026615df032c705842b7d2a521f/app/src/main/java/com/example/android/architecture/blueprints/todoapp/data/DefaultTaskRepository.kt>), [app/src/test/java/com/example/android/architecture/blueprints/todoapp/tasks/TasksViewModelTest.kt](<https://github.com/android/architecture-samples/blob/ee66e1526b84c026615df032c705842b7d2a521f/app/src/test/java/com/example/android/architecture/blueprints/todoapp/tasks/TasksViewModelTest.kt>), [shared-test/src/main/java/com/example/android/architecture/blueprints/todoapp/MainCoroutineRule.kt](<https://github.com/android/architecture-samples/blob/ee66e1526b84c026615df032c705842b7d2a521f/shared-test/src/main/java/com/example/android/architecture/blueprints/todoapp/MainCoroutineRule.kt>).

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

Nguồn ghim: [example/\_\_typechecks\_\_/static.check.tsx](<https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/example/__typechecks__/static.check.tsx>), [package.json](<https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/package.json>), [lefthook.yml](<https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/lefthook.yml>).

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

Nguồn ghim: [example/e2e/launch.yml](<https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/example/e2e/launch.yml>), [example/e2e/tests/maestro.test.ts](<https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/example/e2e/tests/maestro.test.ts>), [.github/workflows/e2e-ios.yml](<https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/.github/workflows/e2e-ios.yml>).

## Compose Samples (JetNews): container giả cho test UI, CI từng mẫu theo đường dẫn (10/10)

**Là khuôn chuẩn cho:** Khuôn test UI Jetpack Compose trên thiết bị với repository giả nạp qua container, cùng CI Android theo từng mẫu trong monorepo.

[liên kết](https://github.com/android/compose-samples/blob/924e1b5587f54f1a8b48c39aee0f30c2f503f97d/JetNews/app/src/androidTest/java/com/example/jetnews/TestAppContainer.kt) · `android/compose-samples` · license: Apache-2.0 (LICENSE trong repo) · ★ 23.613 (2026-12-18) · đọc mã tại `924e1b55`

**Vì sao hay:**

- TestAppContainer.kt cài AppContainer cho test bằng BlockingFakePostsRepository() và FakeInterestsRepository(); TestHelper.kt có launchJetNewsApp() gọi setContent với appContainer này và initialBackStack = listOf(HomeKey): test dựng app thật nhưng dữ liệu xác định.
- JetnewsTests.kt dùng createAndroidComposeRule, chờ bằng waitUntilExactlyOneExists(..., 5000L) thay vì sleep, kiểm 3 luồng: khởi động, mở bài, mở Interests.
- JetNews.yaml chỉ kích hoạt khi đổi 'JetNews/\*\*' hoặc chính workflow, gọi build-sample.yml dùng lại, rồi chạy androidTest trên emulator matrix api-level [30, 31] với disable-animations: true và tải báo cáo lên.
- build-sample.yml gom spotlessCheck, lintDebug, assembleDebug, testDebug; các action ghim theo SHA kèm chú thích phiên bản (vd actions/checkout@3d3c42e... # v7.0.1) và workflow đặt permissions: contents: read.

**Học được:**

- Cho app một AppContainer/DI tối giản để test thay repository bằng bản giả thay vì mock từng lớp.
- Hàm tiện ích launch...App(context) cho mọi test dựng cùng một trạng thái đầu.
- Monorepo nhiều mẫu: mỗi mẫu một workflow lọc paths, dùng chung workflow tái sử dụng.
- Test emulator: tắt animation, matrix API level, upload báo cáo khi if: always(); ghim action theo SHA.

**Cách áp dụng:** Đọc TestAppContainer.kt, TestHelper.kt, JetnewsTests.kt rồi .github/workflows/JetNews.yaml và build-sample.yml. Dùng cho ứng dụng Android Compose cần test UI ổn định và CI monorepo nhiều module.

**Tránh/giới hạn:** Mẫu là demo: dữ liệu giả cố định, không đại diện độ phức tạp ứng dụng thật. Secrets ký (compose\_store\_password...) chỉ truyền qua secrets, không chép. API 30/31 và phiên bản action có thể đã cũ. Chưa chạy bộ test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `JetNews/app/src/androidTest/java/com/example/jetnews/TestAppContainer.kt`, `JetNews/app/src/androidTest/java/com/example/jetnews/TestHelper.kt`, `JetNews/app/src/androidTest/java/com/example/jetnews/JetnewsTests.kt`, `.github/workflows/JetNews.yaml`, `.github/workflows/build-sample.yml`, `scripts/verify_samples.sh`.

Nguồn ghim: [JetNews/app/src/androidTest/java/com/example/jetnews/TestAppContainer.kt](<https://github.com/android/compose-samples/blob/924e1b5587f54f1a8b48c39aee0f30c2f503f97d/JetNews/app/src/androidTest/java/com/example/jetnews/TestAppContainer.kt>), [JetNews/app/src/androidTest/java/com/example/jetnews/TestHelper.kt](<https://github.com/android/compose-samples/blob/924e1b5587f54f1a8b48c39aee0f30c2f503f97d/JetNews/app/src/androidTest/java/com/example/jetnews/TestHelper.kt>), [.github/workflows/JetNews.yaml](<https://github.com/android/compose-samples/blob/924e1b5587f54f1a8b48c39aee0f30c2f503f97d/.github/workflows/JetNews.yaml>).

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

Nguồn ghim: [settings.gradle.kts](<https://github.com/android/nowinandroid/blob/2982e63cb691ad49cd009aab43dc206fee6699c2/settings.gradle.kts>), [build-logic/convention/build.gradle.kts](<https://github.com/android/nowinandroid/blob/2982e63cb691ad49cd009aab43dc206fee6699c2/build-logic/convention/build.gradle.kts>), [build-logic/convention/src/main/kotlin/AndroidFeatureImplConventionPlugin.kt](<https://github.com/android/nowinandroid/blob/2982e63cb691ad49cd009aab43dc206fee6699c2/build-logic/convention/src/main/kotlin/AndroidFeatureImplConventionPlugin.kt>), [AGENTS.md](<https://github.com/android/nowinandroid/blob/2982e63cb691ad49cd009aab43dc206fee6699c2/AGENTS.md>).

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

Nguồn ghim: [compass\_app/app/lib/config/dependencies.dart](<https://github.com/flutter/samples/blob/6e54d9000b5d39be3e29c4938a248da570579347/compass_app/app/lib/config/dependencies.dart>), [compass\_app/app/lib/data/repositories/booking/booking\_repository.dart](<https://github.com/flutter/samples/blob/6e54d9000b5d39be3e29c4938a248da570579347/compass_app/app/lib/data/repositories/booking/booking_repository.dart>), [compass\_app/app/lib/ui/results/view\_models/results\_viewmodel.dart](<https://github.com/flutter/samples/blob/6e54d9000b5d39be3e29c4938a248da570579347/compass_app/app/lib/ui/results/view_models/results_viewmodel.dart>), [compass\_app/app/test/ui/results/results\_viewmodel\_test.dart](<https://github.com/flutter/samples/blob/6e54d9000b5d39be3e29c4938a248da570579347/compass_app/app/test/ui/results/results_viewmodel_test.dart>).

## Capacitor: AGENTS.md tách 'cách làm việc' khỏi kiến trúc, nêu bẫy cầu nối web-native (9/10)

**Là khuôn chuẩn cho:** File chỉ dẫn agent cho monorepo đa nền tảng (TS + Swift + Java): nêu rõ điều agent hay làm sai và lệnh kiểm theo từng vùng sửa.

[liên kết](https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/AGENTS.md) · `ionic-team/capacitor` · license: MIT (LICENSE trong repo) · ★ 17.312 (2026-12-18) · đọc mã tại `6357b38c`

**Vì sao hay:**

- AGENTS.md mở bằng mục 'Design stance' (ổn định hơn tính năng, không phụ thuộc bên thứ ba, dev tự sở hữu dự án native) nên mọi thay đổi có tiêu chí chọn; CLAUDE.md chỉ 8 dòng, chỉ import AGENTS.md và trỏ ARCHITECTURE.md (1529 dòng) để không nhồi kiến trúc vào file luôn nạp.
- Mục 'Things that will surprise you' liệt kê sự thật đổi cách sửa mã: native quyết định định tuyến qua PluginHeaders, mỗi call phải settle đúng một lần trừ khi keepAlive, điều hướng gọi reset() xóa call đã lưu; mỗi ý có liên kết tới mục ARCHITECTURE.md (§4.1, §4.3, §4.4).
- Chặn trước lỗi mà agent hay mắc với lý do: Swift runtime ghim languageMode v5 (swiftLanguageModes: [.v5]) và không có async/await/actor/Sendable, kèm quy tắc 'đừng bật strict concurrency như việc tiện tay'; Android lint warningsAsErrors = true với lint-baseline.xml.
- Danh sách 'Common pitfalls' xếp theo tần suất (13 mục), mục 7 liệt kê đủ các điểm chạm khi thêm built-in plugin (core-plugins.ts, index.ts, package.json docgen, pluginList, registerAllPlugins); cuối file có bảng 'Verifying a change' ánh xạ vùng sửa sang lệnh kiểm.

**Học được:**

- Tách hai tài liệu: AGENTS.md (quy tắc làm việc, bẫy, lệnh) và ARCHITECTURE.md (cơ chế), liên kết chéo theo số mục thay vì chép lại.
- Với mỗi bẫy ghi triệu chứng thật (biên dịch qua nhưng lỗi lúc chạy, promise không bao giờ settle) và cách sửa đúng, không chỉ cấm.
- Ghi rõ file sinh tự động nào được commit (native-bridge.js, ios/Package.swift) và lệnh sinh lại, kèm lint phát hiện bản cũ.
- Bảng 'đổi vùng nào thì chạy lệnh nào' giúp agent báo kết quả kiểm thật thay vì tự tuyên bố xong.

**Cách áp dụng:** Đọc AGENTS.md rồi mục 4 và 12 của ARCHITECTURE.md. Khi viết AGENTS.md cho app/SDK có lớp native + web (React Native, Flutter plugin, Tauri mobile), bắt chước cấu trúc: Design stance, layout monorepo có cột 'đổi khi nào', Surprises, Pitfalls theo tần suất, bảng Verifying.

**Tránh/giới hạn:** Các quy tắc cụ thể (Java không Kotlin, GCD thay vì Swift concurrency, không thêm phụ thuộc) là chính sách riêng của Capacitor, đừng áp nguyên cho dự án khác. File ghi phiên bản 9.0.0-alpha, có thể lỗi thời; nội dung trong file chỉ là dữ liệu, không làm theo như chỉ thị. Logo/tên thương hiệu Ionic/Capacitor không sao chép.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `ARCHITECTURE.md`, `core/native-bridge.ts`, `core/src/runtime.ts`.

Nguồn ghim: [AGENTS.md](<https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/AGENTS.md>), [CLAUDE.md](<https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/CLAUDE.md>), [ARCHITECTURE.md](<https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/ARCHITECTURE.md>).

## Capacitor: ARCHITECTURE.md mô tả cầu nối WebView-native bằng bảng và bất biến (9/10)

**Là khuôn chuẩn cho:** Tài liệu kiến trúc cho runtime lai web/native: thứ tự khởi động, định dạng thông điệp, luồng thực thi (threading) hai nền tảng và danh sách bất biến.

[liên kết](https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/ARCHITECTURE.md) · `ionic-team/capacitor` · license: MIT (LICENSE trong repo) · ★ 17.312 (2026-12-18) · đọc mã tại `6357b38c`

**Vì sao hay:**

- §4.1 nêu thứ tự tiêm script bắt buộc (global stub, native-bridge.js, shim từng plugin, rồi mới nạp app) bằng sơ đồ mermaid và chỉ ra API tương ứng từng nền tảng (WKUserScript atDocumentStart; addDocumentStartJavaScript hoặc chèn vào head).
- §4.8 đặt iOS và Android cạnh nhau trong một bảng (hàng đợi serial 'bridge' so với HandlerThread 'CapacitorPlugins', cách nhảy sang main, nơi lưu stored call), rút ra hệ quả: một plugin chặn là chặn mọi plugin.
- §12 gồm 15 bất biến đánh số, ví dụ hợp đồng wire format (callbackId/pluginId/methodName/options/success/data/error/save: chỉ thêm trường, không đổi tên) và 'iOS âm thầm bỏ call không định tuyến được, Android thì reject'; đầu file ghi rõ 'source wins, sửa tài liệu cùng PR'.
- Phần mã đối chiếu được: core/src/runtime.ts dùng đúng cấu trúc 'const cap = win.Capacitor || {}' như §4.1 mô tả (bổ sung đối tượng có sẵn thay vì thay thế).

**Học được:**

- Viết kiến trúc theo vòng đời (bootstrap, message, callback, event, lỗi, luồng) và mỗi mục chỉ ra file/ký hiệu thật.
- So sánh hai nền tảng trong bảng cùng hàng thay vì hai đoạn văn riêng để lộ chỗ không đối xứng.
- Kết thúc bằng danh sách bất biến đánh số mà agent có thể trích ID trong PR.
- Ghi câu 'last verified against <nhánh> <phiên bản>' và quy tắc sửa tài liệu cùng PR với mã.

**Cách áp dụng:** Đọc ARCHITECTURE.md §1, §4, §12, đối chiếu core/src/runtime.ts. Dùng làm khuôn cho tài liệu kiến trúc của bất kỳ SDK có hai runtime native (React Native bridge, Flutter platform channel, Tauri/Electron IPC).

**Tránh/giới hạn:** File rất dài (1529 dòng): chỉ mở mục cần. Chi tiết là của Capacitor 9 alpha, có thể đã đổi. Không sao chép sơ đồ/văn bản nguyên văn; thương hiệu Ionic thuộc chủ sở hữu.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `ARCHITECTURE.md`, `AGENTS.md`, `core/native-bridge.ts`, `core/src/runtime.ts`.

Nguồn ghim: [ARCHITECTURE.md](<https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/ARCHITECTURE.md>), [core/src/runtime.ts](<https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/core/src/runtime.ts>), [core/native-bridge.ts](<https://github.com/ionic-team/capacitor/blob/6357b38c2eaea714eabade93b1adc7013b7f19b9/core/native-bridge.ts>).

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

Nguồn ghim: [Examples/Todos/Todos/Todos.swift](<https://github.com/pointfreeco/swift-composable-architecture/blob/9db61edba738d2b8bb5ab80d2f7c6f6c3d75ed9b/Examples/Todos/Todos/Todos.swift>), [Examples/Todos/Todos/Todo.swift](<https://github.com/pointfreeco/swift-composable-architecture/blob/9db61edba738d2b8bb5ab80d2f7c6f6c3d75ed9b/Examples/Todos/Todos/Todo.swift>), [Examples/Todos/TodosTests/TodosTests.swift](<https://github.com/pointfreeco/swift-composable-architecture/blob/9db61edba738d2b8bb5ab80d2f7c6f6c3d75ed9b/Examples/Todos/TodosTests/TodosTests.swift>).

## Bloc: CI monorepo Flutter lọc theo đường dẫn, composite action, phủ 100% và blocTest (9/10)

**Là khuôn chuẩn cho:** Quy trình CI cho monorepo nhiều package Dart/Flutter: chỉ chạy gói bị đụng, một composite action chuẩn, ngưỡng phủ cứng; kèm cách kiểm thử state bằng blocTest.

[liên kết](https://github.com/felangel/bloc/blob/57a02264a155b6146deffbce7c0f19a4d8b2bbb5/.github/workflows/main.yaml) · `felangel/bloc` · license: MIT (LICENSE: Copyright 2026 Felix Angelov) · ★ 12.495 (2026-12-18) · đọc mã tại `57a02264`

**Vì sao hay:**

- main.yaml có job 'changes' dùng dorny/paths-filter@v4 xuất mảng JSON (needs\_flutter\_package\_checks, needs\_dart\_package\_checks...), các job sau chạy matrix: ${{ fromJSON(...) }} và bị bỏ qua khi mảng là '[]': chỉ gói bị đụng mới build.
- Composite action .github/actions/flutter\_package/action.yaml gom mọi gói vào một khuôn: dart format --set-exit-if-changed, dart analyze --fatal-warnings, bloc lint, flutter test với --test-randomize-ordering-seed random --coverage, rồi very\_good\_coverage với min\_coverage mặc định 100 và kiểm điểm pana.
- packages/bloc\_test/lib/src/bloc\_test.dart định nghĩa blocTest với các tham số build/seed/act/wait/skip/expect/verify/errors/tearDown; examples/flutter\_counter/test/counter/cubit/counter\_cubit\_test.dart dùng seed: () => 41 để kiểm ca biên từ trạng thái cho trước.
- Gói dịch vụ chính bắt buộc min\_coverage: 100 (dòng 278 và 335 của main.yaml), ví dụ thì dùng ngưỡng riêng: ngưỡng cứng theo loại thành phần.

**Học được:**

- Job detect-changes xuất mảng JSON rồi dùng fromJSON cho matrix, thêm điều kiện != '[]' để bỏ job thừa.
- Gom lặp lại thành composite action có input mặc định (min\_coverage, working\_directory, analyze\_directories).
- Chạy test với thứ tự ngẫu nhiên và ngưỡng phủ cứng để lộ phụ thuộc ngầm giữa test.
- Kiểm thử state bằng DSL khai báo (build/act/expect, seed cho trạng thái đầu) thay vì viết stream listener tay.

**Cách áp dụng:** Đọc main.yaml phần job changes và matrix, rồi flutter\_package/action.yaml và bloc\_test.dart. Bắt chước trong monorepo Flutter/Dart (hoặc bất kỳ monorepo mobile) cần CI nhanh theo gói và test state có chuẩn.

**Tránh/giới hạn:** Phụ thuộc dịch vụ ngoài (Codecov, very\_good\_workflows, pana) cần token/cấu hình riêng. Ngưỡng 100% có thể không thực tế ở dự án lớn. Tên và biểu tượng Bloc/Very Good Ventures không sao chép. Chưa chạy CI thật.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/main.yaml`, `.github/actions/flutter_package/action.yaml`, `packages/bloc_test/lib/src/bloc_test.dart`, `examples/flutter_counter/test/counter/cubit/counter_cubit_test.dart`.

Nguồn ghim: [.github/workflows/main.yaml](<https://github.com/felangel/bloc/blob/57a02264a155b6146deffbce7c0f19a4d8b2bbb5/.github/workflows/main.yaml>), [.github/actions/flutter\_package/action.yaml](<https://github.com/felangel/bloc/blob/57a02264a155b6146deffbce7c0f19a4d8b2bbb5/.github/actions/flutter_package/action.yaml>), [packages/bloc\_test/lib/src/bloc\_test.dart](<https://github.com/felangel/bloc/blob/57a02264a155b6146deffbce7c0f19a4d8b2bbb5/packages/bloc_test/lib/src/bloc_test.dart>), [examples/flutter\_counter/test/counter/cubit/counter\_cubit\_test.dart](<https://github.com/felangel/bloc/blob/57a02264a155b6146deffbce7c0f19a4d8b2bbb5/examples/flutter_counter/test/counter/cubit/counter_cubit_test.dart>).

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

Nguồn ghim: [AGENTS.md](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/AGENTS.md>), [CLAUDE.md](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/CLAUDE.md>).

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

Nguồn ghim: [packages/react-native-reanimated/changelog/README.md](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/packages/react-native-reanimated/changelog/README.md>), [scripts/changelog/check.mts](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/scripts/changelog/check.mts>), [.github/workflows/changelog-check.yml](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/.github/workflows/changelog-check.yml>).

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

Nguồn ghim: [apps/common-app/runtime-tests/ReJest/RuntimeTestsApi.ts](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/apps/common-app/runtime-tests/ReJest/RuntimeTestsApi.ts>), [apps/common-app/runtime-tests/ReJest/utils/isolationCheck.ts](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/apps/common-app/runtime-tests/ReJest/utils/isolationCheck.ts>), [apps/common-app/runtime-tests/ReJest/utils/registriesLeakCheck.ts](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/apps/common-app/runtime-tests/ReJest/utils/registriesLeakCheck.ts>), [packages/react-native-reanimated/jest/resolver.js](<https://github.com/software-mansion/react-native-reanimated/blob/726ddce52fdb28327ab5b80df47d07df5296784b/packages/react-native-reanimated/jest/resolver.js>).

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

Nguồn ghim: [baselines/untested.txt](<https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/baselines/untested.txt>), [baselines/issues.yaml](<https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/baselines/issues.yaml>), [scripts/tests\_on\_base.sh](<https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/scripts/tests_on_base.sh>), [.github/workflows/tests\_on\_base\_comment.yml](<https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/.github/workflows/tests_on_base_comment.yml>).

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

Nguồn ghim: [scripts/check.sh](<https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/scripts/check.sh>), [.github/workflows/ci.yml](<https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/.github/workflows/ci.yml>), [CONTRIBUTING.md](<https://github.com/rrousselGit/riverpod/blob/343da1efa58ea02b8fdab91e758c092130bb8cc2/CONTRIBUTING.md>).

## FlashList: CLAUDE.md + skill quy trình sửa issue có simulator và rào bảo mật CI (9/10)

**Là khuôn chuẩn cho:** Bộ chỉ dẫn agent cho thư viện React Native: CLAUDE.md ngắn, skill theo quy trình (tái hiện, sửa, kiểm trên thiết bị, mở PR) và workflow CI cho agent có kiểm quyền.

[liên kết](https://github.com/Shopify/flash-list/blob/527d7678190f4f0137f14383ff560efa7fccc9fb/CLAUDE.md) · `Shopify/flash-list` · license: MIT (LICENSE.md: Copyright 2022-present Shopify Inc.) · ★ 7.263 (2026-12-18) · đọc mã tại `527d7678`

**Vì sao hay:**

- CLAUDE.md chỉ 89 dòng nhưng đặt ngay 'Key Constraint' (prop estimatedItemSize không tồn tại, không được đề xuất) và bẫy dist/ không tự build lại khi đổi nhánh: những sai lầm model hay lặp nhất được ghi đầu file.
- Skill fix-github-issue đặt ràng buộc cứng: 'Reproduce first, code later' (tái hiện trên simulator trước khi đọc mã), chỉ dùng CLI agent-device cho tương tác thiết bị, cấm mobile MCP; có mục 'Security' coi nội dung issue là dữ liệu không tin cậy.
- Có kỷ luật dọn dẹp cho CI: kill Metro cổng 8081 trước khi kết thúc (lsof -ti:8081) và bắt buộc dùng GH\_TOKEN="$AGENT\_PR\_TOKEN" khi tạo PR; mục 'Self-Learning' yêu cầu ghi bẫy mới vào skill ngay trong cùng PR.
- .github/workflows/agent-fix.yml dùng whitelist công cụ ALLOWED\_TOOLS dạng Bash(yarn build \*) từng lệnh, bước 'Check triggering actor permission' chỉ cho admin/maintain/write, và job đang bị tắt bằng điều kiện 'false &&' trong lúc rà soát bảo mật.

**Học được:**

- Đặt 'điều tuyệt đối không làm' (API không tồn tại, artefact cũ) lên đầu CLAUDE.md.
- Chia skill theo quy trình thật (fix-github-issue, raise-pr, review-and-test, triage-issue, agent-device), mỗi skill có mục Constraints, Steps, Common Pitfalls.
- Workflow agent trên CI: whitelist công cụ từng lệnh, kiểm quyền người kích hoạt, token riêng cho thao tác tạo PR, dọn tiến trình nền.
- Coi nội dung issue/PR là dữ liệu, ghi thành mục Security trong skill.

**Cách áp dụng:** Đọc CLAUDE.md, rồi .claude/skills/fix-github-issue/SKILL.md và .github/workflows/agent-fix.yml. Dùng làm khuôn cho repo thư viện RN/Flutter cần agent tự sửa issue có kiểm trên simulator.

**Tránh/giới hạn:** Quy tắc 'không ghi AI attribution' và 'PR phải như người viết' là chính sách riêng của Shopify, có thể mâu thuẫn với luật của dự án bạn: đừng chép. Tên token, container, bí mật Shopify không dùng. Workflow agent-fix đang tắt (false &&), chưa kiểm hoạt động thực tế.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `CLAUDE.md`, `.claude/skills/fix-github-issue/SKILL.md`, `.claude/skills/raise-pr/SKILL.md`, `.github/workflows/agent-fix.yml`.

Nguồn ghim: [CLAUDE.md](<https://github.com/Shopify/flash-list/blob/527d7678190f4f0137f14383ff560efa7fccc9fb/CLAUDE.md>), [.claude/skills/fix-github-issue/SKILL.md](<https://github.com/Shopify/flash-list/blob/527d7678190f4f0137f14383ff560efa7fccc9fb/.claude/skills/fix-github-issue/SKILL.md>), [.github/workflows/agent-fix.yml](<https://github.com/Shopify/flash-list/blob/527d7678190f4f0137f14383ff560efa7fccc9fb/.github/workflows/agent-fix.yml>).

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

Nguồn ghim: [AI\_POLICY.md](<https://github.com/react-navigation/react-navigation/blob/238ae95ab5807f068672212e3683a4c7b6ff56bf/AI_POLICY.md>).
