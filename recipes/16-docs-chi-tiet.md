# 16 · Tài liệu theo từng loại việc

Hạng mục `docs` tách thành 13 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 16](16-tai-lieu-hoc-tap.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Viết | [1 README](#1-readme) · [2 Hướng dẫn làm việc](#2-hướng-dẫn-làm-một-việc) · [3 Bài học](#3-bài-học-cho-người-mới) · [4 Tra cứu API, CLI](#4-tra-cứu-api-và-dòng-lệnh) · [5 Giải thích, quyết định](#5-giải-thích-và-ghi-quyết-định) · [6 Nhật ký thay đổi](#6-nhật-ký-thay-đổi) |
| Cho agent đọc | [7 Tệp luật và llms.txt](#7-tài-liệu-cho-agent) |
| Dựng và giữ | [8 Trang tài liệu](#8-dựng-trang-tài-liệu) · [9 Kiểm bằng máy](#9-kiểm-tài-liệu-bằng-máy) · [10 Kho tri thức nội bộ](#10-kho-tri-thức-nội-bộ) |
| Dạng khác | [11 Sơ đồ](#11-sơ-đồ) · [12 Bài trình chiếu](#12-bài-trình-chiếu) · [13 PDF, tệp văn phòng](#13-pdf-và-tệp-văn-phòng) |

**Thứ tự cho dự án mới:** 1 → 2 → 9 → 6 → 4, còn lại làm khi có người hỏi. Câu hỏi lặp lại hai lần là đề bài của trang kế tiếp.

**Chọn loại trước khi viết** theo [Diátaxis](https://diataxis.fr/start-here/): người đọc đang học hay đang làm việc, cần hành động hay cần hiểu. Một trang chỉ phục vụ một ô.

## Viết

### 1. README

1. **Chuẩn bị:** một câu nói dự án giúp ai làm gì; lệnh chạy thật trên máy sạch.
2. **Bắt đầu từ:** năm phần: là gì, chạy thử trong 5 phút, dùng khi nào và không dùng khi nào, đi tiếp ở đâu, giấy phép.
3. **Làm:** đưa ảnh hoặc kết quả mẫu lên đầu → lệnh chép được nguyên khối → ghi phiên bản cần có → chuyển phần dài sang trang riêng. Không có tệp giấy phép thì [mặc định giữ mọi quyền](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository), người khác không được sao chép hay phân phối.
4. **Đạt khi:** người chưa biết dự án chạy được trong 10 phút, chỉ với README.
5. **Bàn giao:** chủ của README, cách báo lỗi.
6. **Theo dõi:** câu hỏi lặp trong issue; thử lại lệnh cài ở mỗi bản phát hành.

**Hay hỏng:** mười huy hiệu trước câu đầu tiên; lệnh thiếu biến môi trường; tính năng "sắp có" viết như đã có.

### 2. Hướng dẫn làm một việc

1. **Chuẩn bị:** tên việc bắt đầu bằng động từ; người đọc đã biết gì.
2. **Bắt đầu từ:** tự làm một lần trên máy sạch và ghi lại từng lệnh.
3. **Làm:** nêu kết quả trước → điều kiện cần có → bước đánh số, [điều kiện đặt trước mệnh lệnh](https://developers.google.com/style/highlights), thể chủ động → sau bước quan trọng nói sẽ thấy gì → chỗ hay hỏng → cách hoàn tác.
4. **Đạt khi:** một người thật làm xong mà không hỏi; mọi lệnh đã chạy.
5. **Bàn giao:** ngày kiểm, phiên bản đã thử, chủ trang.
6. **Theo dõi:** chạy lại khi phiên bản chính đổi.

**Hay hỏng:** giải thích lịch sử ở giữa các bước; "chỉ cần cấu hình đơn giản"; viết từ trí nhớ.

### 3. Bài học cho người mới

1. **Chuẩn bị:** một kết quả nhỏ mà thật; người học bắt đầu từ con số không nào.
2. **Bắt đầu từ:** dự án mẫu chạy được, chia thành mốc có thể thấy kết quả.
3. **Làm:** một con đường duy nhất, không rẽ nhánh → mỗi mốc có kết quả nhìn thấy → giải thích tối thiểu, liên kết phần sâu → kèm mã ở từng mốc để người học so.
4. **Đạt khi:** 3 người mới hoàn thành; bạn ngồi nhìn và ghi chỗ họ dừng.
5. **Bàn giao:** mã theo mốc, thời gian thật, việc nên học tiếp.
6. **Theo dõi:** mốc nào bị bỏ dở nhiều nhất.

**Hay hỏng:** đưa ba lựa chọn cho người chưa biết chọn; bài học lẫn tra cứu; bước 7 mặc định thứ chưa từng nhắc.

### 4. Tra cứu API và dòng lệnh

1. **Chuẩn bị:** nguồn duy nhất: đặc tả OpenAPI, chú thích mã hoặc `--help`.
2. **Bắt đầu từ:** sinh từ nguồn: [scalar/scalar](../16-docs-tools/README.md#ch-scalar) hoặc [swagger-api/swagger-ui](../34-backend-data-identity-integration/README.md#anhkysuai-swagger-api-swagger-ui) cho OpenAPI; [sphinx-doc/sphinx](../16-docs-tools/README.md#ch-sphinx) cho Python; [doxygen/doxygen](../16-docs-tools/README.md#n2-doxygen) cho C++.
3. **Làm:** mỗi mục: làm gì, tham số, kiểu, mặc định, lỗi trả về, một ví dụ → cấu trúc giống nhau ở mọi mục → viết tay phần nghĩa, máy sinh phần hình.
4. **Đạt khi:** ví dụ được gọi thật trong CI; thêm tham số mà không có mô tả thì CI đỏ.
5. **Bàn giao:** cách sinh lại, phiên bản nào đang được đỡ.
6. **Theo dõi:** tìm kiếm không ra kết quả; mục được xem nhiều.

**Hay hỏng:** "`userId`: id của user"; không nêu lỗi; tài liệu của bản mới nhất cho người dùng bản cũ.

### 5. Giải thích và ghi quyết định

1. **Chuẩn bị:** câu "vì sao" mà mọi người hay hỏi; các phương án đã cân nhắc.
2. **Bắt đầu từ:** bản ghi quyết định một trang: bối cảnh, phương án, chọn gì, hệ quả, khi nào xét lại.
3. **Làm:** viết ngay lúc quyết → nêu cả điểm yếu của phương án được chọn → đổi ý thì viết bản mới, không sửa bản cũ.
4. **Đạt khi:** người vào sau 6 tháng hiểu vì sao không chọn phương án kia.
5. **Bàn giao:** đánh số, trạng thái, liên kết tới mã.
6. **Theo dõi:** điều kiện xét lại đã xảy ra chưa.

**Hay hỏng:** ghi kết luận mà không ghi lý do; viết bù sau nửa năm; để trong tin nhắn.

### 6. Nhật ký thay đổi

1. **Chuẩn bị:** ai đọc: người dùng, người tích hợp hay người vận hành.
2. **Bắt đầu từ:** `CHANGELOG.md` theo [Keep a Changelog](https://keepachangelog.com/en/1.1.0/): Added, Changed, Deprecated, Removed, Fixed, Security, có mục Unreleased ở đầu, ngày theo ISO 8601. Tự gom từ commit thì dùng [googleapis/release-please](../13-dev-stack-devops/README.md#ch-release-please) rồi sửa lại bằng tay.
3. **Làm:** viết từ phía người dùng → thay đổi phá vỡ đặt trên cùng, kèm việc phải làm → liên kết tới hướng dẫn chuyển.
4. **Đạt khi:** người dùng quyết được có nâng cấp không chỉ bằng mục này.
5. **Bàn giao:** bản phát hành, thẻ git, thông báo.
6. **Theo dõi:** câu hỏi sau phát hành là chỗ nhật ký viết thiếu.

**Hay hỏng:** dán nguyên lịch sử commit; "sửa lỗi và cải thiện"; giấu thay đổi phá vỡ ở dòng 40.

## Cho agent đọc

### 7. Tài liệu cho agent

1. **Chuẩn bị:** ghi lại 5 lần agent làm sai vì thiếu thông tin.
2. **Bắt đầu từ:** [`AGENTS.md`](https://agents.md/), được mô tả là README cho agent: lệnh chạy, lệnh kiểm, quy ước, điều cấm. Tệp gần tệp đang sửa nhất sẽ thắng.
3. **Làm:** chỉ ghi điều agent [không tự thấy được trong repo](https://code.claude.com/docs/en/best-practices), giữ dưới 200 dòng → điều bắt buộc thì chuyển thành hook hoặc CI → với trang tài liệu công khai, thêm [`llms.txt`](https://llmstxt.org/): tiêu đề, tóm tắt, danh sách liên kết có ghi chú, đủ nhỏ để vừa ngữ cảnh → thư viện ngoài thì tra đúng phiên bản bằng [upstash/context7](../16-docs-tools/README.md#docs-version-trust-2026-11-02).
4. **Đạt khi:** 5 việc từng sai nay đúng ở phiên mới; bỏ từng dòng ra thử, dòng nào không đổi kết quả thì xóa.
5. **Bàn giao:** một nguồn duy nhất, tệp riêng từng công cụ chỉ trỏ về đó.
6. **Theo dõi:** cỡ tệp, dòng mâu thuẫn, lệnh đã chết.

**Hay hỏng:** chép README vào; viết hoa toàn bộ luật; để agent tự thêm luật sau mỗi lỗi cho tới 800 dòng.

## Dựng và giữ

### 8. Dựng trang tài liệu

1. **Chuẩn bị:** số trang, có nhiều phiên bản không, ai sửa, có cần riêng tư không.
2. **Bắt đầu từ:** dưới 10 trang thì Markdown trong repo là đủ. Hơn nữa: [withastro/starlight](../16-docs-tools/README.md#ch-starlight) hoặc [vuejs/vitepress](../16-docs-tools/README.md#ch-vitepress) cho gọn; [meta/docusaurus](../16-docs-tools/README.md#ch-docusaurus) khi cần nhiều phiên bản và ngôn ngữ; Python thì [squidfunk/mkdocs-material](../16-docs-tools/README.md#ch-material-for-mkdocs) (xem trạng thái bảo trì trước khi chọn).
3. **Làm:** mục lục theo việc của người đọc, không theo sơ đồ tổ chức → tìm kiếm hoạt động ngoại tuyến bằng [Pagefind/pagefind](../16-docs-tools/README.md#n2-pagefind) → liên kết "sửa trang này" → bản xem trước cho mỗi PR → đổi đường dẫn thì có chuyển hướng.
4. **Đạt khi:** người lạ tìm ra 5 câu trả lời thường gặp, mỗi câu dưới 1 phút; đọc được trên điện thoại.
5. **Bàn giao:** lệnh dựng, nơi đặt, ai duyệt.
6. **Theo dõi:** từ khóa tìm không ra, trang 404, trang không ai xem trong 6 tháng.

**Hay hỏng:** chọn công cụ hai tuần, viết hai giờ; mục "Khác" chứa nửa nội dung; bản cũ đứng đầu kết quả tìm kiếm.

### 9. Kiểm tài liệu bằng máy

1. **Chuẩn bị:** bảng thuật ngữ: từ dùng, từ cấm.
2. **Bắt đầu từ:** [DavidAnson/markdownlint](../16-docs-tools/README.md#ch-markdownlint) cho hình thức, [lycheeverse/lychee](../16-docs-tools/README.md#ch-lychee) cho liên kết.
3. **Làm:** thêm [vale-cli/vale](../16-docs-tools/README.md#factory-docs-executable-2026-11-04) cho thuật ngữ → [crate-ci/typos](../16-docs-tools/README.md#ch-typos) cho lỗi gõ → chạy khối lệnh trong tài liệu bằng [simplistix/sybil](../16-docs-tools/README.md#factory-docs-executable-2026-11-04) hoặc script → coi tài liệu như mã: [cùng git, cùng review, chặn gộp tính năng thiếu tài liệu](https://www.writethedocs.org/guide/docs-as-code/).
4. **Đạt khi:** cài một liên kết hỏng và một ví dụ sai vào nhánh thử thì CI đỏ cả hai.
5. **Bàn giao:** cấu hình, từ điển riêng, cách bỏ qua có lý do.
6. **Theo dõi:** liên kết ngoài chạy theo lịch, không chặn PR.

**Hay hỏng:** luật văn phong tiếng Anh áp lên tiếng Việt; liên kết ngoài chập chờn làm đỏ mọi PR; 400 cảnh báo cũ nên không ai đọc cảnh báo mới.

### 10. Kho tri thức nội bộ

1. **Chuẩn bị:** ai được xem gì; nội dung đang nằm ở đâu; ai là chủ từng mảng.
2. **Bắt đầu từ:** [outline/outline](../36-self-hosting-homelab/README.md#chuyen-outline), [docmost/docmost](../36-self-hosting-homelab/README.md#chuyen-docmost) hoặc [BookStackApp/BookStack](../36-self-hosting-homelab/README.md#n2-bookstack) cho nhóm; ghi chú cá nhân: [logseq/logseq](../35-desktop-productivity-apps/README.md#chuyen-logseq) hoặc [laurent22/joplin](../35-desktop-productivity-apps/README.md#chuyen-joplin). Đọc giấy phép từng bản.
3. **Làm:** chuyển 20 trang được hỏi nhiều nhất trước, không chuyển hết → mỗi trang có chủ và ngày xem lại → mẫu cho biên bản, quy trình, sự cố → đồng bộ quyền với hệ thống đăng nhập.
4. **Đạt khi:** nhân viên mới tự tìm được 10 việc đầu tiên; xuất toàn bộ ra Markdown và mở được.
5. **Bàn giao:** cấu trúc, mẫu, cách backup, cách xuất.
6. **Theo dõi:** trang quá hạn xem lại, trang trùng, quyền của người đã nghỉ.

**Hay hỏng:** chuyển nguyên 2.000 trang cũ; mọi người đều sửa được nên không ai chịu trách nhiệm; mật khẩu nằm trong trang "Hướng dẫn".

## Dạng khác

### 11. Sơ đồ

1. **Chuẩn bị:** một câu hỏi mà sơ đồ trả lời; không có thì viết chữ.
2. **Bắt đầu từ:** [mermaid-js/mermaid](../16-docs-tools/README.md#ch-mermaid) vì nằm trong Markdown và so được khác biệt; bố cục phức tạp: [d2lang/d2](../16-docs-tools/README.md#anhkysuai-2026-11-23-d2); vẽ tay để bàn bạc: [excalidraw/excalidraw](../06-ui-ux-design/README.md#ch-excalidraw).
3. **Làm:** một sơ đồ một ý, dưới 12 ô → mũi tên có động từ → một chiều đọc → chú thích ký hiệu → ô khớp tên thật trong mã.
4. **Đạt khi:** người lạ kể lại đúng luồng sau 30 giây; mỗi ô chỉ ra được chỗ trong mã; có mô tả bằng chữ cho người không thấy hình, theo [cây quyết định của W3C](https://www.w3.org/WAI/tutorials/images/decision-tree/).
5. **Bàn giao:** tệp nguồn cạnh ảnh.
6. **Theo dõi:** đổi kiến trúc thì đổi sơ đồ trong cùng PR.

**Hay hỏng:** vẽ mọi thứ trong một hình; mũi tên không biết là dữ liệu hay lời gọi; chỉ còn ảnh PNG, mất nguồn.

### 12. Bài trình chiếu

1. **Chuẩn bị:** người nghe phải quyết gì hoặc làm gì sau đó; có bao nhiêu phút; đọc hay nghe.
2. **Bắt đầu từ:** viết 8–12 tiêu đề, mỗi tiêu đề là một kết luận. Đọc riêng tiêu đề phải thành câu chuyện.
3. **Làm:** một ý một trang → bằng chứng ngay dưới → chữ đủ lớn cho hàng cuối → phần phụ để cuối → dựng bằng [slidevjs/slidev](../16-docs-tools/README.md#chuyen-slidev) hoặc [marp-team/marp](../16-docs-tools/README.md#anhkysuai-2026-11-23-marp) nếu muốn giữ trong git; cần tệp PowerPoint sửa được: [hugohe3/ppt-master](../16-docs-tools/README.md#chuyen-ppt-master).
4. **Đạt khi:** tập thử đúng giờ; người nghe nói lại được đề nghị chính; mọi con số có nguồn.
5. **Bàn giao:** tệp nguồn, bản PDF, ghi chú người nói.
6. **Theo dõi:** câu hỏi sau buổi trình bày thành trang bổ sung.

**Hay hỏng:** đọc nguyên chữ trên trang; AI sinh số liệu không nguồn; 40 trang cho 10 phút.

### 13. PDF và tệp văn phòng

1. **Chuẩn bị:** in hay xem màn hình; có cần chữ ký không; tạo một lần hay hàng loạt.
2. **Bắt đầu từ:** [typst/typst](../16-docs-tools/README.md#anhkysuai-2026-11-23-typst) cho tài liệu dựng bằng mã; [jgm/pandoc](../16-docs-tools/README.md#chuyen-pandoc) để chuyển định dạng; sửa, ghép, tách tại chỗ: [alam00000/bentopdf](../16-docs-tools/README.md#chuyen-bentopdf); ký điện tử: [documenso/documenso](../36-self-hosting-homelab/README.md#chuyen-documenso) hoặc [docusealco/docuseal](../36-self-hosting-homelab/README.md#chuyen-docuseal).
3. **Làm:** nhúng phông có đủ dấu → tách dữ liệu khỏi mẫu → kiểm ngắt trang với dữ liệu dài nhất và rỗng → gắn thẻ và ngôn ngữ → xóa thông tin ẩn trước khi gửi.
4. **Đạt khi:** mở đúng ở ba trình đọc; chép chữ tiếng Việt từ PDF ra không lỗi; chạy lại cùng dữ liệu ra cùng nội dung.
5. **Bàn giao:** mẫu, dữ liệu mẫu, lệnh dựng, phông và giấy phép phông.
6. **Theo dõi:** tệp lỗi khi chạy hàng loạt, đối soát số tệp vào và ra.

**Hay hỏng:** che chữ bằng ô đen nhưng chữ vẫn chép được; hàng cuối bảng rơi sang trang trống; chữ ký ảnh bị coi là chữ ký số.

**Cần người quyết:** giá trị pháp lý của chữ ký trong việc của bạn.

## Nguồn và giới hạn

Diátaxis, Google, Keep a Changelog, llms.txt, AGENTS.md, Write the Docs, GitHub và W3C đọc ngày 27/12/2026; trang của Claude Code chỉ đọc nguyên văn phần đầu. Các mốc 10 phút, 12 ô, 6 tháng là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 16](../16-docs-tools/README.md).
