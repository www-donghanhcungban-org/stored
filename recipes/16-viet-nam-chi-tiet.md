# 16 · Sản phẩm cho người Việt và dùng lại repo của mình, theo từng loại việc

Hai hạng mục `vietnam`, `own-repo` tách thành 15 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung: [trang nhóm 16](16-tai-lieu-hoc-tap.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Kết quả định dạng `vi-VN` dưới đây được chạy thử ngày 27/12/2026 trên Node.js với dữ liệu CLDR 48. Nội dung pháp lý phải mở văn bản gốc.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Chữ và dữ liệu | [1 Chuẩn hóa chữ](#1-chuẩn-hóa-chữ-việt) · [2 Tìm không dấu](#2-tìm-kiếm-có-dấu-và-không-dấu) · [3 Họ tên](#3-họ-tên-người) · [4 Số điện thoại](#4-số-điện-thoại) · [5 Địa chỉ](#5-địa-chỉ-sau-sáp-nhập) · [6 Tiền, ngày](#6-số-tiền-ngày-giờ) · [7 Gõ tiếng Việt](#7-gõ-tiếng-việt-trong-ứng-dụng) |
| Ngôn ngữ và AI | [8 Biên tập](#8-viết-và-biên-tập-tiếng-việt) · [9 Xử lý ngôn ngữ](#9-tách-từ-nhận-tên-phân-loại) · [10 Chọn model](#10-chọn-và-chấm-model-cho-tiếng-việt) · [11 Dữ liệu](#11-dữ-liệu-tiếng-việt-để-huấn-luyện) · [12 Pháp luật](#12-tra-và-dẫn-văn-bản-pháp-luật) |
| Dùng lại repo của mình | [13 Tìm bài học](#13-tìm-bài-học-từ-dự-án-cũ) · [14 Dự án mới](#14-khởi-tạo-dự-án-mới-từ-khung) · [15 Giữ repo](#15-giữ-repo-của-mình-dùng-lại-được) |

**Thứ tự:** [mục 1](#1-chuẩn-hóa-chữ-việt) là nền của mọi mục sau. Làm sai ở đây thì tìm kiếm, so khớp và đo đều sai theo.

## Chữ và dữ liệu

### 1. Chuẩn hóa chữ Việt

1. **Chuẩn bị:** bộ ca khó: "Nguyễn" dạng NFC và NFD, "đ", hai kiểu đặt dấu "hoà" và "hòa", chữ hoa có hai dấu, văn bản từ bảng mã cũ.
2. **Bắt đầu từ:** chuyển về [NFC](https://www.unicode.org/reports/tr15/) ngay khi nhận dữ liệu, ở **một** hàm chung.
3. **Làm:** chuẩn khi nhập, khi tìm, khi so → giữ bản gốc nếu là chứng từ → chọn một kiểu đặt dấu để hiển thị, đừng sửa tên riêng → CSDL dùng UTF-8, thứ tự sắp theo tiếng Việt.
4. **Đạt khi:** hai cách gõ cùng một tên tìm ra một bản ghi; đi qua nhập, lưu, xuất Excel, PDF không mất dấu nào.
5. **Bàn giao:** hàm chung, bộ ca trong CI.
6. **Theo dõi:** ký tự lạ, chuỗi NFD lọt vào.

**Hay hỏng:** macOS tạo tên tệp dạng tách dấu nên so không khớp; cột quá ngắn cắt giữa chữ; NFKC làm đổi cả ký hiệu.

### 2. Tìm kiếm có dấu và không dấu

1. **Chuẩn bị:** 50 truy vấn thật, gồm không dấu, gõ sai dấu, viết tắt.
2. **Bắt đầu từ:** PostgreSQL: cột phụ đã bỏ dấu. Elasticsearch: [duydo/elasticsearch-analysis-vietnamese](../18-vietnam-community/README.md#ch-elasticsearch-vietnamese-analysis) để tách từ.
3. **Làm:** bỏ dấu bằng cách tách NFD rồi xóa dấu, và **đổi riêng đ thành d**, vì "đ" không tách ra được → khớp có dấu xếp trên khớp không dấu → gợi ý khi không có kết quả.
4. **Đạt khi:** gõ "dang" ra cả "Đặng"; gõ "Đặng" thì "Đặng" đứng trước "Đằng".
5. **Bàn giao:** luật xếp hạng, bộ truy vấn.
6. **Theo dõi:** truy vấn 0 kết quả.

**Hay hỏng:** bỏ dấu cả ở phần hiển thị; "bán" và "bạn" ngang điểm nhau; quên bỏ dấu ở phía truy vấn.

### 3. Họ tên người

1. **Chuẩn bị:** nơi dùng tên: chào, chứng từ, sắp danh sách.
2. **Bắt đầu từ:** **một ô họ tên đầy đủ**; W3C khuyên [dùng nguyên tên người dùng nhập khi có thể, và nêu tên Việt theo thứ tự họ, đệm, tên](https://www.w3.org/International/questions/qa-personal-names).
3. **Làm:** ô dài → cần gọi thân mật thì thêm ô "Muốn được gọi là" → giấy tờ giữ đúng như trên giấy → sắp theo tên thì lấy từ cuối, cho sửa được.
4. **Đạt khi:** người một chữ, người năm chữ, người nước ngoài đều nhập được.
5. **Bàn giao:** quy ước trong tài liệu.
6. **Theo dõi:** than phiền bị gọi sai tên.

**Hay hỏng:** bắt buộc hai ô họ và tên kiểu Mỹ rồi chào "Chào Nguyễn"; tự viết hoa làm sai tên dân tộc; đoán giới tính từ chữ đệm.

### 4. Số điện thoại

1. **Chuẩn bị:** dùng để gọi, nhắn OTP hay làm khóa đăng nhập.
2. **Bắt đầu từ:** [google/libphonenumber](../18-vietnam-community/README.md#factory-vietnam-product-2026-11-04) hoặc bản chuyển ngôn ngữ của nó, vùng mặc định `VN`.
3. **Làm:** nhận cả `0…`, `+84…`, dấu cách, dấu chấm → lưu dạng quốc tế → hiện dạng trong nước → cần chắc chủ số thì gửi mã.
4. **Đạt khi:** bốn cách viết cùng một số ra một bản ghi; số nước ngoài không bị từ chối.
5. **Bàn giao:** hàm chung, bộ ca có số bàn và số ngắn.
6. **Theo dõi:** tỷ lệ mã không tới; cập nhật dữ liệu đầu số.

**Hay hỏng:** "hợp lệ" chỉ là đúng mẫu, không chứng minh số tồn tại hay thuộc về ai; lưu dạng số nên mất số 0 đầu; người khác nhận lại số cũ.

### 5. Địa chỉ sau sáp nhập

1. **Chuẩn bị:** ai cần địa chỉ: giao hàng, hóa đơn, thống kê; hệ thống bên nhận dùng danh mục nào.
2. **Bắt đầu từ:** [thanglequoc/vietnamese-provinces-database](../18-vietnam-community/README.md#ch-vietnamese-provinces-database): 34 tỉnh, có số nghị quyết và phiên bản; tác giả nói không thuộc cơ quan nhà nước.
3. **Làm:** chọn tỉnh, xã, rồi ô chữ tự do → lưu mã **kèm phiên bản danh mục** → giữ nguyên địa chỉ cũ trên chứng từ → bảng nối cũ sang mới → nhận cả cách gọi cũ khi tìm.
4. **Đạt khi:** khách gõ tên huyện cũ vẫn tìm ra; đơn cũ in lại đúng như lúc lập.
5. **Bàn giao:** nguồn, ngày, cách cập nhật.
6. **Theo dõi:** nghị quyết mới.

**Hay hỏng:** bắt chọn huyện khi cấp huyện không còn trong danh mục mới; ghi đè địa chỉ cũ hàng loạt; dữ liệu bản đồ kèm theo chưa rõ quyền phân phối.

### 6. Số tiền, ngày, giờ

1. **Chuẩn bị:** nơi nhập, nơi hiện, nơi xuất cho kế toán.
2. **Bắt đầu từ:** `Intl` với `vi-VN`: cho ra `1.234.567,5`, `1.500.000 ₫`, `27/12/2026`.
3. **Làm:** đồng Việt Nam lưu bằng số nguyên → nhập nhận cả dấu chấm và dấu phẩy nhưng **hiện lại để xác nhận** → giờ lưu UTC, hiện theo `Asia/Ho_Chi_Minh` → ngày sinh lưu là ngày, không có giờ → đọc số thành chữ có test cho 0, 1.000.005, "mười lăm", "hai mươi mốt".
4. **Đạt khi:** xuất Excel mở ở máy cài tiếng Anh vẫn đúng số.
5. **Bàn giao:** hàm chung, bộ ca.
6. **Theo dõi:** sai lệch làm tròn trong đối soát.

**Hay hỏng:** `1.500` hiểu là một phẩy năm; ngày 3/4 thành 4 tháng 3; ngày sinh lệch một hôm vì múi giờ.

### 7. Gõ tiếng Việt trong ứng dụng

1. **Chuẩn bị:** bộ gõ người dùng hay dùng, ô có xử lý phím: tìm kiếm, soạn thảo, chat.
2. **Bắt đầu từ:** để trình duyệt và hệ điều hành lo, đừng tự xử lý từng phím.
3. **Làm:** chờ sự kiện kết thúc gõ rồi mới tìm hoặc gửi → Enter khi đang gõ dở không gửi tin → thử Telex trên Windows, macOS, Android, iOS → thử gõ rất nhanh.
4. **Đạt khi:** gõ "Nguyễn Thị Ánh" nhanh trong mọi ô không mất, không lặp chữ.
5. **Bàn giao:** bộ ca gõ tay cho ô soạn thảo.
6. **Theo dõi:** lỗi theo bộ gõ và trình duyệt.

**Hay hỏng:** tin gửi đi giữa chừng "Nguyê"; giới hạn độ dài tính cả phím đang gõ; máy Linux dùng [BambooEngine/ibus-bamboo](../18-vietnam-community/README.md#n2-ibus-bamboo) trong khi chính README nói dự án đình trệ.

## Ngôn ngữ và AI

### 8. Viết và biên tập tiếng Việt

1. **Chuẩn bị:** người đọc, giọng, bảng thuật ngữ của mình.
2. **Bắt đầu từ:** [jangtrinh/design-os-vietnamese](../18-vietnam-community/README.md#5d-hồ-sơ-jangtrinhdesign-os-vietnamese-16-skill-viết-tiếng-việt-theo-ngành-linter-tất-định-và-kho-tri-thức-có-neo-sha-256-link-người-dùng-gửi-đọc-mã-3112026) để xem luật câu dịch máy (giấy phép cấm làm sản phẩm cạnh tranh); kiểm máy bằng [vale-cli/vale](../16-docs-tools/README.md#factory-docs-executable-2026-11-04) với bảng của mình.
3. **Làm:** đọc to → bỏ câu bị động dịch từ tiếng Anh, bỏ "một cách", "sự" thừa → một khái niệm một từ → giữ thuật ngữ quen dùng, giải thích lần đầu → người Việt khác đọc.
4. **Đạt khi:** người đọc không nhận ra là bài dịch; số và tên khớp bản gốc.
5. **Bàn giao:** bài, bảng thuật ngữ cập nhật.
6. **Theo dõi:** lỗi lặp thành luật máy.

**Hay hỏng:** máy sửa "đúng ngữ pháp" làm mất giọng; dịch sát "take care of" thành "chăm sóc"; dấu câu kiểu Anh trong văn bản hành chính.

### 9. Tách từ, nhận tên, phân loại

1. **Chuẩn bị:** 200 mẫu thật đã gán tay.
2. **Bắt đầu từ:** [undertheseanlp/underthesea](../18-vietnam-community/README.md#ch-underthesea) (Apache-2.0) cho việc cơ bản; phân loại nhiều dữ liệu: tinh chỉnh [VinAIResearch/PhoBERT](../18-vietnam-community/README.md#ch-phobert) (bản v2 là AGPL, nên kiểm trước khi nhúng).
3. **Làm:** thử luật đơn giản và LLM nhỏ làm mốc → so trên 200 mẫu → PhoBERT đòi văn bản **đã tách từ** đúng cách nó được huấn luyện → đo riêng tiếng lóng, không dấu.
4. **Đạt khi:** hơn mốc ở nhóm quan trọng, không chỉ ở trung bình.
5. **Bàn giao:** model, phiên bản, bộ mẫu.
6. **Theo dõi:** từ mới, chủ đề mới.

**Hay hỏng:** tách từ khác lúc huấn luyện làm điểm tụt; [vncorenlp/VnCoreNLP](../18-vietnam-community/README.md#ch-vncorenlp) GPL nhúng vào sản phẩm đóng; tải trọng số từ nguồn không ghim.

### 10. Chọn và chấm model cho tiếng Việt

1. **Chuẩn bị:** 50–100 ca của **mình**, có vùng miền, không dấu, thuật ngữ ngành.
2. **Bắt đầu từ:** bảng công khai chỉ để lọc: [ZaloAI-Jaist/VMLU](../18-vietnam-community/README.md#ch-vmlu), [aisingapore/SEA-HELM](../18-vietnam-community/README.md#ch-sea-helm). Tìm kiếm: [longstnguyen/ViRE](../18-vietnam-community/README.md#5c-vietnamese-domain-evaluation).
3. **Làm:** cùng prompt, cùng tham số → người Việt chấm mù → tách lỗi: sai nghĩa, văn dịch, bịa, sai dấu → tính tiền mỗi ca, vì tiếng Việt có thể tốn token hơn.
4. **Đạt khi:** chọn theo bộ của mình, có khoảng dao động.
5. **Bàn giao:** bộ ca, kết quả, ngày, phiên bản model.
6. **Theo dõi:** chạy lại khi nhà cung cấp đổi bản.

**Hay hỏng:** bảng xếp hạng đóng băng từ 2024; đề thi công khai đã nằm trong dữ liệu huấn luyện; chỉ thử giọng Bắc.

### 11. Dữ liệu tiếng Việt để huấn luyện

1. **Chuẩn bị:** mục đích, quyền, dữ liệu cá nhân có trong đó không.
2. **Bắt đầu từ:** dữ liệu của chính mình có đồng ý; bộ có giấy phép rõ cho **dữ liệu**, không chỉ cho mã.
3. **Làm:** ghi nguồn từng phần → lọc trùng, NFC, bỏ rác → che thông tin riêng → tách tập kiểm trước khi làm gì khác.
4. **Đạt khi:** trả lời được "câu này lấy từ đâu, được dùng làm gì".
5. **Bàn giao:** phiếu mô tả dữ liệu.
6. **Theo dõi:** yêu cầu gỡ bỏ.

**Hay hỏng:** [binhvq/news-corpus](../18-vietnam-community/README.md#n2-binhvq-news-corpus) từng được trích nhiều nay đã ngừng phân phối, là bài học về dữ liệu cào; [Xdao85/VNHSGE](../18-vietnam-community/README.md#ch-vnhsge) không có giấy phép; "trên mạng có sẵn" không phải là được phép.

**Cần người quyết:** dùng dữ liệu khách hàng để huấn luyện.

### 12. Tra và dẫn văn bản pháp luật

1. **Chuẩn bị:** câu hỏi cụ thể, ngày xảy ra sự việc.
2. **Bắt đầu từ:** cổng văn bản chính thức; [danh sách trạng thái ở STANDARDS](../STANDARDS.md) chỉ là điểm bắt đầu, nhiều dòng là nguồn thứ cấp.
3. **Làm:** số hiệu → cơ quan, ngày ban hành, ngày hiệu lực → văn bản nào sửa, thay → đọc đúng điều, khoản → trích nguyên văn kèm ngày tra.
4. **Đạt khi:** người khác mở liên kết thấy đúng câu đã trích.
5. **Bàn giao:** bảng trích dẫn, câu còn chưa rõ.
6. **Theo dõi:** văn bản sửa đổi.

**Hay hỏng:** AI trích điều khoản không có thật; dùng bản đã hết hiệu lực; bài báo tóm tắt thay cho văn bản.

**Cần người quyết:** luật sư kết luận.

## Dùng lại repo của mình

### 13. Tìm bài học từ dự án cũ

1. **Chuẩn bị:** mô tả vướng mắc trong một câu.
2. **Bắt đầu từ:** [mục 23](../23-own-repos-lessons/README.md), rồi tìm trong các repo của mình theo tên lỗi, tên thư viện.
3. **Làm:** tìm chỗ đã giải → đọc **lý do** trong ADR, PR, tệp bẫy → mang bản nhỏ nhất → viết test chứng minh nó chạy ở chỗ mới → ghi nguồn.
4. **Đạt khi:** test mới đỏ khi bỏ đoạn mang sang.
5. **Bàn giao:** commit có dẫn repo và commit gốc.
6. **Theo dõi:** sửa ở nơi mới có cần sửa lại nơi cũ không.

**Hay hỏng:** chép cả thư mục cấu hình; mang cả lỗi cũ sang; tin mô tả trong catalog thay vì mở repo, vì nhiều mô tả từng phải đính chính.

### 14. Khởi tạo dự án mới từ khung

1. **Chuẩn bị:** loại dự án, quy mô, lệnh kiểm chuẩn.
2. **Bắt đầu từ:** [www-donghanhcungban-org/x-templates](../23-own-repos-lessons/README.md#x-templates-factory-evidence).
3. **Làm:** lấy bản phát hành có số → điền tên, lệnh, điểm dừng → chạy kiểm tự có → **cố ý làm hỏng** để chắc cổng đỏ → xóa phần không dùng.
4. **Đạt khi:** máy sạch dựng được bằng một lệnh; mỗi cổng đã thấy đỏ một lần.
5. **Bàn giao:** phiên bản khung, phần đã sửa.
6. **Theo dõi:** cập nhật khung theo đợt, đọc nhật ký thay đổi.

**Hay hỏng:** để nguyên chỗ `[ĐIỀN]`; sửa thẳng tệp của khung nên không nâng được; khung nặng hơn dự án.

### 15. Giữ repo của mình dùng lại được

1. **Chuẩn bị:** danh sách repo, repo nào còn sống.
2. **Bắt đầu từ:** README nói đúng trạng thái: đang làm, thử nghiệm, đã dừng.
3. **Làm:** có tệp giấy phép đúng chủ → mô tả khớp mã → bí mật đã quét và thu hồi → bản sao của người khác thì ghi nguồn, như [www-donghanhcungban-org/reveser](../23-own-repos-lessons/README.md#ch-reveser-mirror-morluto-rea) là bản sao của `morluto/rea` → repo dừng thì lưu trữ.
4. **Đạt khi:** người lạ đọc README 2 phút biết dùng được không.
5. **Bàn giao:** bảng repo, trạng thái, người giữ.
6. **Theo dõi:** rà mỗi quý: mô tả lệch, phụ thuộc có lỗ hổng.

**Hay hỏng:** README nói một sản phẩm mà mã đã thành sản phẩm khác; giấy phép còn chỗ trống tên chủ; repo công khai chứa dữ liệu khách.

**Cần người quyết:** công khai một repo đang riêng tư.

## Nguồn và giới hạn

UAX #15 và trang tên người của W3C đọc ngày 27/12/2026. Dữ liệu địa giới, model, giấy phép lấy từ hồ sơ trong kho, đọc 11/2026. Phần gõ chữ và "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo.

Chi tiết: [mục 18](../18-vietnam-community/README.md), [mục 23](../23-own-repos-lessons/README.md). Đọc và chép tiếng Việt: [giọng nói, ảnh](03-giong-noi-hinh-anh-chi-tiet.md). Kiểm sản phẩm theo luật: [kiểm soát](09-kiem-soat-chi-tiet.md).
