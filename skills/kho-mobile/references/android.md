# Android

Ba thứ mã cũ hay sai trên Android mới: vẽ tràn viền, bàn phím, và gói phát hành đã qua R8.

## Tràn viền

App nhắm SDK 35 trở lên chạy tràn viền trên Android 15. Gọi `enableEdgeToEdge()` **trước** `setContent`; mỗi Activity một lần.

| Chỗ | Đúng | Sai hay gặp |
|---|---|---|
| Danh sách | Đưa `innerPadding` của Scaffold vào `contentPadding` | `Modifier.padding(innerPadding)` lên danh sách: dòng bị cắt cứng ở mép thay vì trượt dưới thanh hệ thống |
| Khung con tự đệm | `consumeWindowInsets(innerPadding)` ở cha | Đệm hai lần |
| Nút nổi, thanh dưới tự viết | `safeDrawingPadding()` hoặc phần inset đúng cạnh | Nút nằm dưới thanh điều hướng 3 nút |
| `NavigationSuiteScaffold` | Để từng màn bên trong tự xử lý | Đặt `safeDrawingPadding` lên chính nó; khung này không truyền đệm xuống |
| Có thanh dưới riêng | `window.isNavigationBarContrastEnforced = false` | Dải mờ đè lên thanh |

Thử ở cả điều hướng cử chỉ và 3 nút, xoay ngang, có tai thỏ.

## Bàn phím che ô nhập

1. Activity đặt `android:windowSoftInputMode="adjustResize"`.
2. Google khuyên `Modifier.fitInside(WindowInsetsRulers.Ime.current)` trước, vì ít giật và không cộng đệm hai lần. Phiên bản Compose của dự án chưa có thì `Modifier.imePadding()`, đặt **trước** `verticalScroll()`; ngược lại thì phần đệm nằm trong vùng cuộn và ô vẫn bị che.
3. Chỉ một nơi xử lý bàn phím. Scaffold mặc định không tính bàn phím; nhưng đã đặt `contentWindowInsets = WindowInsets.safeDrawing` thì **đã có**, thêm `imePadding()` là đệm hai lần.
4. Khung chat: danh sách cuộn theo tới tin cuối khi bàn phím mở, chỉ khi người dùng đang ở cuối.

## Nút Back

Từ API 36 kiểu Back xem trước bật mặc định; API 33–35 phải đặt `android:enableOnBackInvokedCallback="true"` (theo android/skills). Ghi đè `onBackPressed` không còn được gọi trong kiểu này; dùng `BackHandler` hoặc `OnBackPressedDispatcher`, và **chỉ bật khi có việc cần chặn**. Chặn Back để hỏi "bạn có chắc" chỉ hợp lý khi có dữ liệu chưa lưu.

Bật "Không giữ hoạt động" trong tùy chọn nhà phát triển rồi đi hết luồng: chồng màn và chữ đang nhập phải còn.

## ANR

Muốn kết luận phải chứng minh **cả hai**: đoạn mã chạy trên luồng chính, và nó chặn. Hàm `suspend` hay tên có "load" chưa chứng minh gì. `viewModelScope` chạy trên luồng chính theo mặc định, nên đọc tệp trong đó vẫn chặn nếu không chuyển sang `Dispatchers.IO`.

Tìm theo thứ tự: `runBlocking`; `SharedPreferences.commit()`; đọc cơ sở dữ liệu, tệp, mạng; chờ khóa mà luồng khác giữ; gọi liên tiến trình chậm; `onReceive` làm việc dài. Vết ANR dừng ở `nativePollOnce` khi hàng đợi vẫn đầy có thể là rò rào đồng bộ, do sửa View từ luồng khác, chứ không phải "luồng đang rảnh".

## R8 và bản release

- Dùng `proguard-android-optimize.txt`, `isMinifyEnabled = true`, `isShrinkResources = true`. AGP 9.3 có khối `optimization { enable = true }` thay cho cách này.
- Xóa luật giữ quá rộng: `-keep class androidx.** { *; }`, `-dontobfuscate`, `-dontoptimize`. Thư viện hiện hành tự mang luật.
- Model Gson từ 2.11 có `@SerializedName` không cần giữ cả gói. Model không có chú thích đó thì tên trường bị đổi và JSON ra rỗng, không báo lỗi.
- Lỗi chỉ có ở release: đọc vết sập qua `mapping.txt` của **đúng bản đó**, tìm lớp gọi bằng phản chiếu, thêm luật hẹp cho riêng nó.

## Compose chậm

Đo ở release, có R8, có baseline profile. Debug chậm là bình thường.

1. Trạng thái đổi mỗi khung (cuộn, kéo) phải đọc muộn: `Modifier.offset { IntOffset(x(), 0) }`, không `Modifier.offset(x.dp)`.
2. `key` của `LazyColumn` là chuỗi hoặc số ổn định; danh sách nhiều kiểu thì khai `contentType`.
3. Đừng rải `@Immutable` hay đổi hết sang `ImmutableList` trước khi có báo cáo vẽ lại: chế độ bỏ qua mạnh (strong skipping) đã lo phần lớn.
4. Trạng thái của ViewModel thu bằng `collectAsStateWithLifecycle()`.

## Trang nhớ 16 KB

App nhắm Android 15 trở lên phải chạy được trên máy 64-bit dùng trang 16 KB. **Từ 1/2/2027 Play không cho phát hành bản cập nhật chưa đạt** ([trang chính thức](https://developer.android.com/guide/practices/page-sizes)). Từ AGP 8.5.1 và NDK r28 trở lên thì mã tự dựng đã căn sẵn; còn lại là thư viện dựng sẵn. Chỉ thư viện `.so` cho `arm64-v8a` và `x86_64` bị ảnh hưởng, kể cả thư viện **của bên thứ ba** trong app React Native mới.

Ba lỗi khác nhau, cách chữa khác nhau:

| Lỗi | Chữa |
|---|---|
| Đoạn LOAD của tệp ELF căn 4096 | Nâng gói, hoặc nhà cung cấp dựng lại. Đóng gói lại **không** đủ |
| Cuối GNU_RELRO lệch 16 KB, sau nó còn dữ liệu ghi được; app sập SIGSEGV lúc chạy dù LOAD đã căn 16384 | Dựng lại bằng NDK r28 trở lên; NDK cũ hơn thì thêm cờ `-Wl,-z,max-page-size=16384 -Wl,-z,common-page-size=16384` |
| `.so` không nén nằm lệch trong APK | Nâng AGP lên 8.5.1 trở lên. Chưa nâng được thì nén `.so`: `packagingOptions { jniLibs { useLegacyPackaging = true } }`, đổi lại app chiếm nhiều chỗ hơn khi cài. Tự chạy `zipalign` chỉ cứu APK phát thẳng; nộp AAB thì Play tự sinh APK nên việc đó không có tác dụng |

```bash
python3 scripts/can_16kb.py app-release.apk
zipalign -c -P 16 -v 4 app-release.apk
```

Script đọc cả ba điều kiện, không cần Android SDK; `zipalign` là phép kiểm chính thức cho điều kiện thứ ba. AAB thì script chỉ kiểm được ELF: tạo gói bằng `bundletool build-apks --bundle=app.aab --output=app.apks` rồi chạy script trên `app.apks`, nó mở từng APK bên trong. `zipalign` không đọc được tệp `.apks`: giải nén rồi chạy trên từng APK trong `splits/` có mã native. Đạt cả ba vẫn phải mở app trên máy ảo 16 KB, vì mã có thể viết cứng số 4096.

## Quyền

- Không lưu "đã được cấp" vào bộ nhớ: người dùng thu hồi bất cứ lúc nào. Hỏi hệ thống mỗi lần dùng.
- Chọn ảnh: Photo Picker, không xin quyền đọc ảnh. Chọn người: máy từ API 37 dùng `ContactsPickerSessionContract.ACTION_PICK_CONTACTS`; máy thấp hơn **không có** màn này, dùng `Intent.ACTION_PICK` (app nhắm API 37 thì hệ thống tự nâng `ACTION_PICK` lên màn chọn mới). Hai đường trả kết quả khác nhau, phải có nhánh cho máy cũ ([Contact Picker](https://developer.android.com/about/versions/17/features/contact-picker)).
- Vị trí nền xin **riêng và sau** khi đã có vị trí lúc dùng app; xin gộp trên Android 11 trở lên bị bỏ qua.
- Dịch vụ chạy nền trước khai đúng `android:foregroundServiceType` cho từng dịch vụ.
- Thành phần có `intent-filter` phải khai `android:exported`; đã mở ra ngoài thì coi mọi dữ liệu trong intent là không tin được.
