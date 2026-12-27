# 01 · Mẫu trang, dựng giao diện bằng AI và đa ngôn ngữ theo từng loại việc

Ba hạng mục `layout-template`, `ai-ui-generator`, `localization` tách thành 13 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 01](01-giao-dien-web-app.md); hướng thẩm mỹ: [thiết kế](01-thiet-ke-chi-tiet.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Mẫu và AI cho bạn **điểm bắt đầu**, không cho sản phẩm. Giấy phép của mã, ảnh demo và phông thường khác nhau.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Mẫu có sẵn | [1 Trang quản trị](#1-trang-quản-trị-nội-bộ) · [2 Khung SaaS](#2-khung-ứng-dụng-saas) · [3 Khối trang giới thiệu](#3-trang-giới-thiệu-từ-khối-dựng-sẵn) · [4 Trang tĩnh, desktop](#4-trang-tĩnh-và-app-desktop) · [5 Dọn mẫu](#5-dọn-mẫu-trước-khi-dùng-thật) |
| Để AI dựng | [6 Ảnh thành mã](#6-từ-ảnh-chụp-thành-mã) · [7 Lời thành app](#7-từ-lời-mô-tả-thành-app-chạy-thử) · [8 Đưa vào repo](#8-đưa-bản-ai-dựng-vào-repo-thật) |
| Đa ngôn ngữ | [9 Tách chuỗi](#9-tách-chuỗi-trong-mã) · [10 Số nhiều, độ dài](#10-số-nhiều-ngày-độ-dài-chữ) · [11 Quy trình dịch](#11-quy-trình-dịch-có-người-duyệt) · [12 Dịch bằng AI](#12-dịch-bằng-ai-trong-ci) · [13 Đọc nhanh](#13-dịch-để-đọc-nhanh) |

**Thứ tự:** danh sách trang cần → chọn mẫu hoặc để AI dựng nháp → [mục 5](#5-dọn-mẫu-trước-khi-dùng-thật) → nối dữ liệu thật. Tách chuỗi chữ ngay từ đầu nếu sẽ có ngôn ngữ thứ hai.

## Mẫu có sẵn

### 1. Trang quản trị nội bộ

1. **Chuẩn bị:** danh sách bảng dữ liệu, vai trò, API đang có.
2. **Bắt đầu từ:** React, nhiều thao tác thêm sửa xóa: [refinedev/refine](../06-ui-ux-design/README.md#ch-refine) hoặc [marmelab/react-admin](../06-ui-ux-design/README.md#anhkysuai-marmelab-react-admin) (bản doanh nghiệp trả phí). Vue: [vbenjs/vue-vben-admin](../06-ui-ux-design/README.md#anhkysuai-vbenjs-vue-vben-admin). HTML thuần: [tabler/tabler](../06-ui-ux-design/README.md#anhkysuai-tabler-tabler) hoặc [ColorlibHQ/AdminLTE](../06-ui-ux-design/README.md#anhkysuai-colorlibhq-adminlte).
3. **Làm:** nối **một** bảng thật từ đầu tới cuối → phân trang và lọc ở máy chủ → quyền ở máy chủ → rồi mới nhân ra bảng khác.
4. **Đạt khi:** bảng 100 nghìn dòng vẫn mở nhanh; người không quyền gọi thẳng API bị từ chối.
5. **Bàn giao:** mẫu một bảng chuẩn để làm theo, phiên bản khung.
6. **Theo dõi:** gói phụ thuộc có lỗ hổng, bản lớn kế tiếp.

**Hay hỏng:** ẩn trang theo vai trò ở trình duyệt rồi coi là phân quyền; khung lọc trên 25 dòng đang hiện thay vì toàn bộ; 28 trang mẫu còn nguyên trong sản phẩm.

### 2. Khung ứng dụng SaaS

1. **Chuẩn bị:** đăng nhập, gói cước, cài đặt, nhóm; dịch vụ ngoài chấp nhận được.
2. **Bắt đầu từ:** Vite và shadcn: [satnaing/shadcn-admin](../06-ui-ux-design/README.md#ch-shadcn-admin); Next.js: [Kiranism/next-shadcn-dashboard-starter](../06-ui-ux-design/README.md#ch-next-shadcn-dashboard-starter) (buộc dùng Clerk); chỉ cần khối: [tremorlabs/tremor-blocks](../06-ui-ux-design/README.md#ch-tremor-blocks) (dừng từ 1/2025, chép về rồi tự nuôi).
3. **Làm:** giữ khung trang, thanh bên, bảng, form → thay dữ liệu giả từng trang → trạng thái rỗng, đang tải, lỗi → đặt lại màu và chữ theo [token](01-thiet-ke-chi-tiet.md#4-hệ-thiết-kế-và-token).
4. **Đạt khi:** tài khoản mới tinh, không dữ liệu, vẫn hiểu phải làm gì.
5. **Bàn giao:** danh sách phần giữ và phần bỏ.
6. **Theo dõi:** chi phí dịch vụ bắt buộc của mẫu.

**Hay hỏng:** biểu đồ đẹp vì số giả đẹp; mẫu buộc vào một nhà cung cấp đăng nhập; trang cài đặt không lưu gì.

### 3. Trang giới thiệu từ khối dựng sẵn

1. **Chuẩn bị:** một thông điệp, bằng chứng thật, ảnh thật.
2. **Bắt đầu từ:** [markmead/hyperui](../06-ui-ux-design/README.md#ch-hyperui) (MIT, chép dán); [themesberg/flowbite](../06-ui-ux-design/README.md#ch-flowbite) (nhiều khối nằm ở bản trả phí).
3. **Làm:** viết chữ trước → chọn 5–7 khối theo chữ → thống nhất khoảng cách, bo góc, cỡ chữ → bỏ khối "được tin dùng bởi" nếu không có thật → đo tốc độ.
4. **Đạt khi:** 5 giây đầu người lạ nói được đây là gì; không còn chữ mẫu, logo mẫu.
5. **Bàn giao:** trang, ảnh có quyền dùng.
6. **Theo dõi:** tỷ lệ bấm nút chính.

**Hay hỏng:** ghép khối từ ba bộ ba phong cách; [htmlstreamofficial/preline](../06-ui-ux-design/README.md#ch-preline-ui) có điều khoản cấm sản phẩm cạnh tranh; mẫu portfolio của [once-ui-system/core](../06-ui-ux-design/README.md#ch-once-ui-core) cấm dùng thương mại.

### 4. Trang tĩnh và app desktop

1. **Chuẩn bị:** có thật sự cần khung không; trình duyệt cũ nhất.
2. **Bắt đầu từ:** trang HTML: [h5bp/html5-boilerplate](../06-ui-ux-design/README.md#anhkysuai-h5bp-html5-boilerplate), chỉ lấy phần hiểu. Electron với React: [electron-react-boilerplate/electron-react-boilerplate](../06-ui-ux-design/README.md#anhkysuai-electron-react-boilerplate-electron-react-boilerplate).
3. **Làm:** chép từng tệp có lý do → đặt tiêu đề, mô tả, ảnh chia sẻ, biểu tượng → tiêu đề bảo mật ở máy chủ → bỏ tệp không dùng.
4. **Đạt khi:** giải thích được từng tệp còn lại; điểm tốc độ và trợ năng đạt mức đặt.
5. **Bàn giao:** repo gọn.
6. **Theo dõi:** rà mẫu gốc có bản vá bảo mật.

**Hay hỏng:** chép cả repo của tác giả mẫu, gồm CI và kịch bản phát hành của họ; giữ cách làm cho trình duyệt đã chết.

### 5. Dọn mẫu trước khi dùng thật

1. **Chuẩn bị:** commit nguyên mẫu làm mốc, ghi tên và phiên bản.
2. **Bắt đầu từ:** liệt kê trang, gói, ảnh, phông, khóa, địa chỉ mạng có trong mẫu.
3. **Làm:** xóa trang thừa → gỡ gói thừa → thay ảnh, phông không rõ quyền → tìm khóa và mã đo lường của tác giả → quét lỗ hổng → thay tên, biểu tượng → chạy lại.
4. **Đạt khi:** tìm tên mẫu trong mã ra 0 kết quả ngoài phần ghi công; không gọi mạng tới nơi lạ.
5. **Bàn giao:** tệp ghi công giấy phép, danh sách đã bỏ.
6. **Theo dõi:** khác biệt với mẫu gốc nếu còn muốn cập nhật.

**Hay hỏng:** dữ liệu và tài khoản mẫu `admin/admin` lên production; [ant-design/ant-design-pro](../06-ui-ux-design/README.md#anhkysuai-ant-design-ant-design-pro) có lệnh rút gọn xóa vĩnh viễn nhiều trang, nên commit trước; mua giao diện giá rẻ gỡ bản quyền có kèm mã độc.

## Để AI dựng

### 6. Từ ảnh chụp thành mã

1. **Chuẩn bị:** ảnh đủ nét, cỡ thật, quyền dùng thiết kế đó.
2. **Bắt đầu từ:** agent viết mã sẵn có của bạn, đưa ảnh và hệ component hiện có. Công cụ riêng: [abi/screenshot-to-code](../08-awesome-lists-learning/README.md#6c523-trợ-lý-lập-trình-ai) (cần khóa API trả phí).
3. **Làm:** nêu component **phải dùng lại** → dựng khung rồi mới chi tiết → chụp cùng cỡ màn, đặt cạnh ảnh gốc → sửa 3 khác biệt lớn nhất mỗi lượt → điện thoại, trạng thái, bàn phím.
4. **Đạt khi:** so ảnh cùng cỡ lệch dưới mức đặt; không có component mới trùng component cũ.
5. **Bàn giao:** mã đã rà, ảnh so sánh.
6. **Theo dõi:** phần AI hay sai thì ghi vào tệp luật.

**Hay hỏng:** đẹp ở 1440 px, vỡ ở 390 px; chữ và số trong ảnh bị viết cứng; chép nguyên trang người khác.

### 7. Từ lời mô tả thành app chạy thử

1. **Chuẩn bị:** một luồng, dữ liệu mẫu, điều sẽ học được từ bản thử.
2. **Bắt đầu từ:** dịch vụ như v0 hoặc Lovable ([hồ sơ](../06-ui-ux-design/README.md)); tự host: [stackblitz-labs/bolt.diy](../06-ui-ux-design/README.md#ch-bolt-diy) (phần chạy mã trong trình duyệt có giấy phép thương mại riêng). [wandb/openui](../06-ui-ux-design/README.md#ch-openui-w-b) gần như ngừng từ 9/2025.
3. **Làm:** tả người dùng, việc, dữ liệu, trạng thái → một màn → đưa 3 người dùng thử → giữ lại **bài học**, coi mã là nháp.
4. **Đạt khi:** trả lời được câu hỏi ban đầu trong một tuần.
5. **Bàn giao:** nháp, ghi chú, quyết định đi tiếp hay bỏ.
6. **Theo dõi:** tiền theo lượt sinh.

**Hay hỏng:** đưa bản thử thẳng cho khách thật; bảng dữ liệu ai cũng đọc được vì chưa bật luật quyền; khóa bí mật nằm trong mã trình duyệt.

**Cần người quyết:** đưa dữ liệu khách hàng thật vào dịch vụ ngoài.

### 8. Đưa bản AI dựng vào repo thật

1. **Chuẩn bị:** hệ thiết kế, luật mã, bộ test của repo.
2. **Bắt đầu từ:** coi bản nháp là **đặc tả bằng hình**, viết lại bằng component của mình.
3. **Làm:** cắt thành PR nhỏ → thay màu, cỡ chữ cứng bằng token → nối dữ liệu qua lớp có sẵn → trạng thái rỗng, lỗi, chậm → kiểm bàn phím → test luồng chính.
4. **Đạt khi:** qua cùng cổng kiểm với mã người viết; gói mới thêm vào đều có lý do.
5. **Bàn giao:** PR, ảnh trước và sau.
6. **Theo dõi:** mã trùng, tệp phình.

**Hay hỏng:** dán nguyên 900 dòng một tệp; ba thư viện biểu tượng; [21st-dev/magic-mcp](../22-motion-design-animation/README.md#ch-magic-mcp-21st-dev) kéo component ngoài về mà không ai đọc.

## Đa ngôn ngữ

### 9. Tách chuỗi trong mã

1. **Chuẩn bị:** ngôn ngữ, chuỗi pháp lý, nơi sinh chữ ngoài giao diện: email, PDF, thông báo lỗi.
2. **Bắt đầu từ:** React: [lingui/js-lingui](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02); đã dùng định dạng ICU: [formatjs/formatjs](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-formatjs); nhiều khung: [i18next/i18next](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02).
3. **Làm:** cả câu một khóa → biến có tên → ghi chú ngữ cảnh cho người dịch → chuỗi giả kéo dài, có dấu → CI chặn chuỗi cứng và khóa thiếu. Với Lingui, kiểm nghiêm ngặt áp ngôn ngữ dự phòng **trước**, nên đếm riêng khóa còn thiếu của từng ngôn ngữ.
4. **Đạt khi:** 0 chuỗi cứng ở luồng chính; đổi ngôn ngữ không sót email.
5. **Bàn giao:** tệp chuỗi, bảng thuật ngữ.
6. **Theo dõi:** khóa thiếu, khóa chết.

**Hay hỏng:** nối "Có " + n + " đơn"; dùng câu tiếng Anh làm khóa rồi sửa câu làm mất bản dịch; ngôn ngữ dự phòng che mất chỗ thiếu.

### 10. Số nhiều, ngày, độ dài chữ

1. **Chuẩn bị:** ngôn ngữ sẽ hỗ trợ và luật số nhiều của từng tiếng.
2. **Bắt đầu từ:** `Intl` và cú pháp số nhiều của thư viện, không tự viết `if (n > 1)`.
3. **Làm:** tiếng Việt chỉ có một dạng cho số đếm, còn **số thứ tự có hai dạng** (chạy `Intl.PluralRules('vi')` để xem) → chừa chỗ cho chữ dài: từ tiếng Anh sang tiếng châu Âu, [chuỗi dưới 10 ký tự có thể dài gấp 2–3 lần, trên 70 ký tự khoảng 1,3 lần](https://www.w3.org/International/articles/article-text-size) → ngày, tiền theo ngôn ngữ, múi giờ theo người dùng.
4. **Đạt khi:** thử 0, 1, 2, 5, 21 ở từng ngôn ngữ; nút ngắn không vỡ với chuỗi giả gấp ba.
5. **Bàn giao:** bộ ca, ảnh các màn chật.
6. **Theo dõi:** than phiền chữ bị cắt.

**Hay hỏng:** chỉ thử tiếng Anh và tiếng Việt rồi thêm tiếng Ba Lan; cố định chiều rộng nút; đảo thứ tự biến trong câu dịch.

### 11. Quy trình dịch có người duyệt

1. **Chuẩn bị:** người dịch, người duyệt mỗi ngôn ngữ, chuỗi rủi ro.
2. **Bắt đầu từ:** [WeblateOrg/weblate](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02) (GPL) nối thẳng git; ít chuỗi thì PR là đủ.
3. **Làm:** bảng thuật ngữ trước → nối repo → bật **bước duyệt** và cấp quyền theo ngôn ngữ → kiểm biến, thẻ, độ dài tự động → ảnh màn hình cho người dịch → gộp vào mỗi bản phát hành.
4. **Đạt khi:** chuỗi rủi ro nào cũng có tên người duyệt; biến trong câu dịch khớp bản gốc.
5. **Bàn giao:** bảng thuật ngữ, quy trình, danh sách người.
6. **Theo dõi:** chuỗi chưa duyệt, thời gian chờ.

**Hay hỏng:** bật công cụ mà quên bật duyệt; người dịch chỉ thấy khóa `btn.ok2`; đổi câu gốc mà bản dịch cũ vẫn được coi là đúng.

**Cần người quyết:** văn bản pháp lý, y tế, giá cả.

### 12. Dịch bằng AI trong CI

1. **Chuẩn bị:** bảng thuật ngữ, 100 câu mẫu đã duyệt, chuỗi nào không gửi ra ngoài.
2. **Bắt đầu từ:** script gọi model với bảng thuật ngữ; có sẵn: [lingodotdev/lingo.dev](../06-ui-ux-design/README.md#n2-lingo-dev) (dịch qua dịch vụ của họ, dòng lệnh có gửi số liệu dùng).
3. **Làm:** chỉ dịch khóa **đã đổi** → kiểm biến và thẻ bằng mã → so với 100 câu mẫu → mở PR → người duyệt phần rủi ro.
4. **Đạt khi:** biến không đổi 100%; người bản ngữ chấm mẫu ngẫu nhiên đạt mức đặt.
5. **Bàn giao:** PR bản dịch, tệp khóa, phiên bản model.
6. **Theo dõi:** câu bị người sửa thì vào bảng thuật ngữ.

**Hay hỏng:** dịch lại cả tệp mỗi lần làm loạn bản đã duyệt; dịch cả tên biến; "Home" thành "Nhà ở" vì thiếu ngữ cảnh.

### 13. Dịch để đọc nhanh

1. **Chuẩn bị:** tài liệu có được gửi ra ngoài không.
2. **Bắt đầu từ:** trang web song ngữ: [fishjar/kiss-translator](../13-dev-stack-devops/README.md#anhkysuai-2026-11-23-kiss-translator); chọn chữ, chụp ảnh trên macOS: [tisfeng/Easydict](../16-docs-tools/README.md#anhkysuai-2026-11-23-easydict); bài báo khoa học: [windingwind/zotero-pdf-translate](../16-docs-tools/README.md#anhkysuai-2026-11-23-zotero-pdf-translate).
3. **Làm:** đặt chế độ song ngữ để đối chiếu → tắt trên trang ngân hàng, email → tài liệu mật dùng model tại máy → câu quan trọng đọc lại bản gốc.
4. **Đạt khi:** hiểu ý chính; mọi con số trích ra đã đối chiếu bản gốc.
5. **Bàn giao:** không cần.
6. **Theo dõi:** quyền của tiện ích trình duyệt sau mỗi lần cập nhật.

**Hay hỏng:** tiện ích đọc được mọi trang bạn mở; trích bản dịch máy như lời tác giả.

## Nguồn và giới hạn

Bảng độ dài chữ của W3C đọc ngày 27/12/2026, tính cho tiếng Anh sang các tiếng châu Âu, **không** phải tiếng Việt. Dạng số nhiều của tiếng Việt chạy thử trên Node.js với dữ liệu CLDR 48. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo.

Chi tiết: [mục 06](../06-ui-ux-design/README.md). Hiển thị chữ Việt: [frontend mục 9](01-frontend-chi-tiet.md#9-đa-ngôn-ngữ-và-tiếng-việt), [sản phẩm cho người Việt](16-viet-nam-chi-tiet.md).
