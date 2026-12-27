# 01 · Thiết kế giao diện theo từng loại việc

Ba hạng mục `design-skill`, `design-tool`, `ui-library` (kèm `agentic-ui`) tách thành 15 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung nằm ở [trang nhóm 01](01-giao-dien-web-app.md); phần viết mã ở [frontend theo loại việc](01-frontend-chi-tiet.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Đẹp là việc người duyệt; máy chỉ bắt được lỗi.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Hướng | [1 Chọn phong cách](#1-chọn-hướng-thị-giác) · [2 Màu](#2-hệ-màu) · [3 Chữ](#3-chữ-và-nhịp) · [4 Hệ thiết kế](#4-hệ-thiết-kế-và-token) |
| Màn hình | [5 Trang giới thiệu](#5-trang-giới-thiệu-sản-phẩm) · [6 Dashboard](#6-dashboard-và-màn-quản-trị) · [7 Luồng nhiều bước](#7-luồng-nhiều-bước) · [8 Trạng thái và câu chữ](#8-trạng-thái-và-câu-chữ) |
| Thành phần | [9 Chọn thư viện component](#9-chọn-thư-viện-component) · [10 Trình soạn thảo](#10-trình-soạn-thảo-văn-bản) · [11 Biểu tượng, minh họa](#11-biểu-tượng-và-minh-họa) |
| Làm cùng AI, Figma | [12 Skill thiết kế](#12-dùng-skill-thiết-kế-cho-agent) · [13 Figma và mã](#13-figma-và-mã) · [14 Giao diện do agent dựng](#14-giao-diện-do-agent-dựng-lúc-chạy) |
| Kiểm | [15 Rà soát thiết kế](#15-rà-soát-trước-khi-phát-hành) |

**Thứ tự cho sản phẩm mới:** 1 → 3 → 2 → làm một màn khó (5, 6 hoặc 7) → 8 → 4 → 15. Tách hệ thiết kế **sau** khi có một màn đạt, không làm trước.

## Hướng

### 1. Chọn hướng thị giác

1. **Chuẩn bị:** ba tính từ và ba tính từ **không phải**; người dùng, bối cảnh, nội dung thật.
2. **Bắt đầu từ:** 5–8 ảnh sản phẩm thật, ghi "lấy nhịp chữ của ảnh 1, mật độ của ảnh 3". Danh mục hệ thiết kế để tham khảo: [alexpate/awesome-design-systems](../08-awesome-lists-learning/README.md#anhkysuai-2026-11-23-alexpate-awesome-design-systems), [VoltAgent/awesome-design-md](../06-ui-ux-design/README.md#awesome-design-md-2026-12-17).
3. **Làm:** dựng cùng một màn theo 3 hướng **khác hẳn** (bố cục, chữ, mật độ; không chỉ đổi màu) → đặt cạnh nhau → chọn → ghi một câu "điểm nhận ra" của sản phẩm.
4. **Đạt khi:** che logo vẫn nhận ra; hướng chọn chịu được nội dung dài và ảnh xấu.
5. **Bàn giao:** ảnh đã chọn, lý do loại hai hướng kia, `DESIGN.md`.
6. **Theo dõi:** màn mới có lạc hướng không.

**Hay hỏng:** ba hướng chỉ khác màu nút; chép một trang nổi tiếng; duyệt bằng chữ giả.

### 2. Hệ màu

1. **Chuẩn bị:** màu thương hiệu có sẵn, cần tối hay không, có biểu đồ không.
2. **Bắt đầu từ:** thang có sẵn [radix-ui/colors](../06-ui-ux-design/README.md#ch-radix-colors), hoặc sinh thang đều tương phản bằng [evilmartians/harmony](../06-ui-ux-design/README.md#ch-harmony-evil-martians); thử nhanh với shadcn: [jnsahaj/tweakcn](../06-ui-ux-design/README.md#ch-tweakcn).
3. **Làm:** nền trung tính trước, một màu nhấn → đặt tên theo vai trò: nền, bề mặt, chữ, chữ phụ, viền, nhấn, lỗi, cảnh báo → dựng bản tối riêng, không đảo → kiểm từng **cặp** chữ và nền: [4,5:1, chữ lớn 3:1](https://www.w3.org/WAI/WCAG22/quickref/).
4. **Đạt khi:** mọi cặp đạt ở cả hai chế độ, gồm trạng thái di chuột và tắt; trạng thái không chỉ phân biệt bằng màu.
5. **Bàn giao:** bảng cặp màu và tỷ lệ, token.
6. **Theo dõi:** màu lẻ xuất hiện trong mã.

**Hay hỏng:** chữ xám nhạt trên trắng; nền tím chuyển sắc mặc định; đen tuyền với trắng tuyền ở chế độ tối.

### 3. Chữ và nhịp

1. **Chuẩn bị:** phông có **đủ dấu tiếng Việt** và giấy phép dùng cho web, app.
2. **Bắt đầu từ:** một phông, hai độ đậm, thang 5–6 cỡ. Thêm phông thứ hai chỉ cho tiêu đề.
3. **Làm:** thân chữ 16 px trở lên trên web → dòng dài 45–75 ký tự → dòng cao rộng hơn tiếng Anh để "Ế", "Ậ" không cắt → khoảng cách theo thang cố định → số trong bảng dùng chữ số đều bề rộng.
4. **Đạt khi:** nheo mắt vẫn thấy thứ bậc; đoạn thử `Nguyễn Ngọc Ểnh Ưỡng` không cắt dấu, không rơi phông; người đọc nới giãn chữ [theo mức WCAG 1.4.12](https://www.w3.org/WAI/WCAG22/quickref/) vẫn đọc được.
5. **Bàn giao:** thang chữ, tệp phông đã cắt bộ ký tự, giấy phép.
6. **Theo dõi:** cỡ chữ lẻ; dung lượng phông.

**Hay hỏng:** phông đẹp thiếu dấu nên lệch từng chữ; giãn chữ hoa có dấu sai; bảy cỡ chữ trên một màn.

### 4. Hệ thiết kế và token

1. **Chuẩn bị:** ít nhất 3 màn đã đạt; kiểm kê màu, cỡ, nút đang có.
2. **Bắt đầu từ:** token theo [định dạng của DTCG](https://www.designtokens.org/tr/2025.10/format/) (`$value`, `$type`), dựng ra nhiều nền bằng [style-dictionary/style-dictionary](../06-ui-ux-design/README.md#ch-style-dictionary).
3. **Làm:** ba tầng: giá trị gốc → vai trò → component → 8–12 component dùng nhiều nhất trước → mỗi component: khi nào dùng, khi nào không, trạng thái, bàn phím → chuyển dần, có lint chặn giá trị lẻ, ví dụ [shadcn-ui/lint](../06-ui-ux-design/README.md#ch-shadcn-lint).
4. **Đạt khi:** đổi màu nhấn ở một chỗ thì mọi nơi đổi; người mới dựng một màn mà không hỏi.
5. **Bàn giao:** token, story, nhật ký thay đổi, chủ.
6. **Theo dõi:** tỷ lệ màn dùng hệ, component bị chép ra sửa riêng.

**Hay hỏng:** làm hệ trước khi có sản phẩm; 60 component không ai dùng; một nút có 14 tùy chọn.

## Màn hình

### 5. Trang giới thiệu sản phẩm

1. **Chuẩn bị:** ai, đau gì, hành động duy nhất muốn họ làm; bằng chứng thật.
2. **Bắt đầu từ:** viết chữ trước: tiêu đề nói kết quả, một câu nói cho ai, một nút.
3. **Làm:** ảnh sản phẩm **thật** ở màn đầu → nỗi đau → cách giải quyết → bằng chứng → giá → băn khoăn → nút lại lần nữa → bỏ mọi mục không giúp quyết định. Khối dựng sẵn để tham khảo: [magicuidesign/magicui](../22-motion-design-animation/README.md#ch-magic-ui), [DavidHDev/react-bits](../22-motion-design-animation/README.md#ch-react-bits) (cấm bán lại chính bộ component).
4. **Đạt khi:** người lạ nhìn 5 giây nói đúng đây là gì, cho ai; nút chính thấy ngay ở 375 px; nội dung chính hiện dưới 2,5 giây.
5. **Bàn giao:** nguồn của mọi con số và lời khen.
6. **Theo dõi:** tỷ lệ bấm nút chính, chỗ thoát.

**Hay hỏng:** "Nâng tầm trải nghiệm"; ba thẻ có biểu tượng giống mọi trang; logo khách hàng không có phép; hiệu ứng cuộn chiếm quyền cuộn.

### 6. Dashboard và màn quản trị

1. **Chuẩn bị:** 3 việc người dùng làm mỗi ngày; dữ liệu nhiều nhất và rỗng.
2. **Bắt đầu từ:** danh sách việc cần xử lý, không phải hàng thẻ số. Component dày dữ liệu: [ant-design/ant-design](../06-ui-ux-design/README.md#ch-ant-design), [mantinedev/mantine](../06-ui-ux-design/README.md#ch-mantine) hoặc [TanStack/table](../06-ui-ux-design/README.md#anhkysuai-tanstack-table).
3. **Làm:** điều cần chú ý lên đầu → bảng có lọc giữ trên URL → thao tác hàng loạt có hoàn tác → mật độ chọn được → phím tắt cho việc lặp → ẩn thứ người dùng không có quyền **và** chặn ở máy chủ.
4. **Đạt khi:** việc hay làm nhất xong trong dưới 5 thao tác; bảng 10.000 dòng vẫn dùng được.
5. **Bàn giao:** ma trận vai trò và màn.
6. **Theo dõi:** bộ lọc hay dùng thành mặc định; nút không ai bấm.

**Hay hỏng:** bốn thẻ số không so với gì; mỗi thao tác một hộp thoại; bảng trên điện thoại chỉ là bảng thu nhỏ.

### 7. Luồng nhiều bước

1. **Chuẩn bị:** vẽ mọi nhánh, gồm bỏ dở, quay lại, hết phiên, thất bại.
2. **Bắt đầu từ:** bỏ bước. Hỏi thông tin đúng lúc cần, không hỏi hết ở đầu.
3. **Làm:** mỗi bước một quyết định → cho biết còn bao xa → tự lưu → Quay lại không mất dữ liệu → bước không hoàn tác được có màn xem lại → lỗi chỉ đường sửa.
4. **Đạt khi:** 5 người thật làm xong không cần giúp; đóng trình duyệt giữa chừng rồi quay lại vẫn tiếp tục được.
5. **Bàn giao:** sơ đồ luồng, danh sách sự kiện đo.
6. **Theo dõi:** tỷ lệ rơi từng bước, thời gian từng bước.

**Hay hỏng:** bắt tạo tài khoản trước khi thấy giá trị; nút hủy giấu đi; màn thành công không nói việc tiếp theo.

### 8. Trạng thái và câu chữ

1. **Chuẩn bị:** bảng màn × trạng thái: rỗng lần đầu, rỗng do lọc, đang tải, lỗi, thiếu quyền, một, rất nhiều, chữ dài.
2. **Bắt đầu từ:** viết câu thật cho từng ô, chưa cần hình.
3. **Làm:** màn rỗng nói làm gì tiếp → lỗi nói chuyện gì, dữ liệu còn không, làm gì → nút là động từ cụ thể ("Xóa 3 đơn", không phải "Đồng ý") → xưng hô thống nhất → không đổ lỗi cho người dùng.
4. **Đạt khi:** mỗi ô có story; đọc to nghe như người nói; không câu nào chỉ là "Có lỗi xảy ra".
5. **Bàn giao:** bảng câu chữ và thuật ngữ.
6. **Theo dõi:** lỗi hay gặp nhất, câu hỏi gửi hỗ trợ.

**Hay hỏng:** dịch máy từ tiếng Anh; đùa ở màn lỗi thanh toán; khung chờ mãi không hết.

## Thành phần

### 9. Chọn thư viện component

1. **Chuẩn bị:** khung, mức tùy biến, số người bảo trì, yêu cầu tiếp cận.
2. **Bắt đầu từ:** muốn sở hữu mã: [shadcn-ui/ui](../06-ui-ux-design/README.md#ch-shadcn-ui) (React), [unovue/shadcn-vue](../06-ui-ux-design/README.md#ch-shadcn-vue) (Vue). Muốn đủ sẵn cho nội bộ: [mui/material-ui](../06-ui-ux-design/README.md#ch-mui), [ant-design/ant-design](../06-ui-ux-design/README.md#ch-ant-design), [element-plus/element-plus](../06-ui-ux-design/README.md#anhkysuai-element-plus-element-plus). Muốn hành vi không kèm hình: [radix-ui/primitives](../06-ui-ux-design/README.md#ch-radix-ui), [mui/base-ui](../06-ui-ux-design/README.md#ch-base-ui), [chakra-ui/ark](../06-ui-ux-design/README.md#ch-ark-ui). Dịch vụ công: [alphagov/govuk-frontend](../06-ui-ux-design/README.md#ch-gov-uk-frontend), [uswds/uswds](../06-ui-ux-design/README.md#ch-uswds).
3. **Làm:** dựng thử 3 thứ khó: chọn có tìm kiếm, chọn ngày, bảng → thử bàn phím, trình đọc màn hình, tiếng Việt → đo dung lượng → xem nhịp phát hành và giấy phép phần nâng cao → đổi token cho ra chất riêng.
4. **Đạt khi:** ba thứ khó đạt; biết cách sửa khi thư viện không chiều.
5. **Bàn giao:** quyết định, danh sách component được dùng.
6. **Theo dõi:** bản phá vỡ, trạng thái bảo trì.

**Hay hỏng:** trộn ba thư viện; để mặc định nên giống mọi trang; thư viện đã ngừng, ví dụ [Shopify/polaris-react-archive](../06-ui-ux-design/README.md#ch-polaris) nay ở trạng thái lưu trữ.

### 10. Trình soạn thảo văn bản

1. **Chuẩn bị:** cần đậm, nghiêng, danh sách hay cần khối, bảng, cùng soạn; lưu ra dạng gì.
2. **Bắt đầu từ:** ô nhập thường với Markdown nếu đủ. Hơn nữa: [ueberdosis/tiptap](../06-ui-ux-design/README.md#anhkysuai-ueberdosis-tiptap), [ianstormtaylor/slate](../06-ui-ux-design/README.md#anhkysuai-ianstormtaylor-slate) hoặc [codex-team/editor.js](../06-ui-ux-design/README.md#anhkysuai-codex-team-editor-js); mã nguồn: [microsoft/monaco-editor](../06-ui-ux-design/README.md#anhkysuai-microsoft-monaco-editor).
3. **Làm:** chốt lược đồ nội dung trước → thử **bộ gõ tiếng Việt** (Telex, VNI, bàn phím điện thoại) ngay ngày đầu → dán từ Word và Google Docs → hoàn tác → lọc HTML ở máy chủ → tự lưu.
4. **Đạt khi:** gõ "đường" bằng ba bộ gõ không lặp hay mất chữ; dán tài liệu lạ không vỡ; nội dung cũ mở được sau khi nâng cấp.
5. **Bàn giao:** lược đồ, cách chuyển phiên bản nội dung.
6. **Theo dõi:** lỗi mất nội dung, là loại lỗi nặng nhất.

**Hay hỏng:** lưu HTML thô không lọc; thử trên máy tính mà quên Android; cùng soạn thảo khi chưa có nhu cầu.

### 11. Biểu tượng và minh họa

1. **Chuẩn bị:** danh sách khái niệm cần hình; cái nào chữ là đủ.
2. **Bắt đầu từ:** **một** bộ: [lucide-icons/lucide](../06-ui-ux-design/README.md#ch-lucide) hoặc [tabler/tabler-icons](../06-ui-ux-design/README.md#anhkysuai-tabler-tabler-icons); nén SVG bằng [svg/svgo](../06-ui-ux-design/README.md#anhkysuai-svg-svgo).
3. **Làm:** cùng độ dày nét và lưới → nút chỉ có hình phải có tên → minh họa cùng góc nhìn, bảng màu → hình do AI tạo thì ghi nguồn, kiểm chữ và chi tiết → dạng SVG đi theo màu chữ.
4. **Đạt khi:** 5 người đoán đúng nghĩa biểu tượng không có nhãn; rõ ở 16 px.
5. **Bàn giao:** tệp nguồn, giấy phép.
6. **Theo dõi:** hình không dùng, dung lượng.

**Hay hỏng:** trộn bốn bộ; dùng emoji làm biểu tượng chính; biểu tượng thay cho chữ ở việc quan trọng.

## Làm cùng AI, Figma

### 12. Dùng skill thiết kế cho agent

1. **Chuẩn bị:** `DESIGN.md`, ảnh tham chiếu, nội dung thật. Thiếu ba thứ này thì skill nào cũng cho ra trang chung chung.
2. **Bắt đầu từ:** **một** skill định hướng: [nextlevelbuilder/ui-ux-pro-max-skill](../06-ui-ux-design/README.md#ch-ui-ux-pro-max), [Leonxlnx/taste-skill](../06-ui-ux-design/README.md#ch-taste-skill) hoặc frontend-design trong [anthropics/claude-plugins-official](../03-agentic-patterns-loops/README.md#ch-ralph-wiggum-loop-plugin); và **một** bộ dò lỗi: [pbakaus/impeccable](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026).
3. **Làm:** đọc skill trước khi cài → cho agent làm 2 hướng → chụp ảnh, so với tham chiếu, nêu 3 điểm yếu → sửa → dừng sau 3 vòng, người quyết.
4. **Đạt khi:** cùng đề bài, bản có skill thắng bản không có khi người chấm **không biết** bản nào; bộ dò 0 lỗi.
5. **Bàn giao:** skill và phiên bản đã dùng, ảnh từng vòng.
6. **Theo dõi:** dấu vết lặp lại giữa các dự án: cùng phông, cùng bố cục.

**Hay hỏng:** năm skill cùng lúc; để model tự chấm đẹp; skill "chống rập khuôn" lại tạo ra một khuôn mới.

### 13. Figma và mã

1. **Chuẩn bị:** tệp Figma đã dùng biến, tự dàn, đặt tên lớp; component đã có trong mã.
2. **Bắt đầu từ:** [figma/mcp-server-guide](../06-ui-ux-design/README.md#7ze-kiểm-ảnh-bộ-skill-figma-cho-claude-telos-academy-11-skill-từ-figma-use-tới-cc-figma-tokens-ảnh-người-dùng-gửi-đọc-mã-16112026) hoặc [GLips/Figma-Context-MCP](../06-ui-ux-design/README.md#ch-framelink-mcp-for-figma-figma-context-mcp), chọn **một khung** nhỏ. Công cụ mở thay Figma: [penpot/penpot](../06-ui-ux-design/README.md#7zg-hồ-sơ-penpotpenpot-nền-tảng-thiết-kế-mã-mở-tự-host-design-token-gốc-mcp-server-chính-thức-ảnh-readme-người-dùng-gửi-đọc-mã-19112026).
3. **Làm:** nối biến Figma với token → nối component Figma với component mã → dựng khung → so ảnh cùng bề rộng → bổ sung trạng thái mà Figma không vẽ → một bên là nguồn thật, ghi rõ bên nào.
4. **Đạt khi:** mã dùng component có sẵn, không sinh `div` đè số; chênh lệch nhìn thấy đều có lý do.
5. **Bàn giao:** bảng nối, chỗ cố ý khác.
6. **Theo dõi:** lệch token giữa hai bên.

**Hay hỏng:** đưa cả tệp 80 khung; tọa độ tuyệt đối; Figma chỉ có chữ ngắn đẹp.

### 14. Giao diện do agent dựng lúc chạy

1. **Chuẩn bị:** việc nào chữ không đủ: chọn, so sánh, xác nhận, điền.
2. **Bắt đầu từ:** giao thức có sẵn: [AG-UI](https://docs.ag-ui.com/introduction) nối agent với giao diện, dạng luồng sự kiện; [a2ui-project/a2ui](../04-protocols-standards/README.md#ch-a2ui) cho mô tả giao diện.
3. **Làm:** agent chỉ **chọn** từ danh mục component đã duyệt và điền dữ liệu, không sinh mã chạy → kiểm theo lược đồ → hiện đang làm gì, cho dừng → việc có hậu quả thì nút xác nhận do ứng dụng vẽ, kèm dữ liệu thật.
4. **Đạt khi:** dữ liệu sai lược đồ thì rơi về chữ; nội dung ngoài không vẽ được nút giả; dùng được bằng bàn phím.
5. **Bàn giao:** danh mục component, quyền của từng hành động.
6. **Theo dõi:** tỷ lệ rơi về chữ, việc bị hủy.

**Hay hỏng:** chạy HTML do model sinh ngay trong trang có phiên đăng nhập; giao diện nhảy khi chữ đang chảy; không có nút dừng.

## Kiểm

### 15. Rà soát trước khi phát hành

1. **Chuẩn bị:** ảnh chụp mọi màn ở 320, 375, 768, 1440; sáng và tối.
2. **Bắt đầu từ:** làm việc chính một lần như người mới, ghi mọi chỗ khựng.
3. **Làm:** thứ bậc → nhất quán → trạng thái → bàn phím → [vùng chạm 24 × 24 px trở lên](https://www.w3.org/WAI/WCAG22/quickref/), Android khuyên [48 × 48 dp, cách nhau 8 dp](https://support.google.com/accessibility/android/answer/7101858) → chữ dài, ảnh hỏng, mạng chậm → mỗi góp ý ghi: ở đâu, hại gì, sửa sao, nặng hay nhẹ.
4. **Đạt khi:** 0 lỗi nặng; mỗi lỗi nhẹ có quyết định sửa hay để.
5. **Bàn giao:** danh sách xếp theo mức hại, ảnh trước và sau.
6. **Theo dõi:** lỗi lặp lại thành luật lint hoặc mục trong `DESIGN.md`.

**Hay hỏng:** góp ý "chưa đã mắt"; 60 góp ý không xếp hạng; rà bằng Figma thay vì bản chạy thật.

## Nguồn và giới hạn

WCAG, DTCG, Android Accessibility và AG-UI đọc ngày 27/12/2026; vài tiêu chí WCAG đọc qua bản tóm tắt, nên mở lại nguyên văn trước khi nghiệm thu. Các mốc 5 giây, 45–75 ký tự, 5 người, 3 vòng là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 06](../06-ui-ux-design/README.md).
