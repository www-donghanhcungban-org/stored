# 16 · Tài liệu, học tập và tri thức

**Đích:** người đọc làm được việc sau khi đọc, tìm lại được khi cần, và biết nội dung còn đúng hay không.

Gồm các hạng mục: `docs`, `learning`, `awesome-list`, `vietnam`, `own-repo`.

> Làm một việc cụ thể: xem [tài liệu theo 13 loại việc](16-docs-chi-tiet.md) (README, hướng dẫn, tài liệu cho agent, sơ đồ, PDF); [học tập theo 11 loại việc](16-hoc-tap-chi-tiet.md) (ngôn ngữ, nghề, phỏng vấn, chọn tài nguyên); [tiếng Việt và dữ liệu Việt Nam theo 15 loại việc](16-viet-nam-chi-tiet.md) (chuẩn hóa dấu, tìm không dấu, địa chỉ, số tiền, repo nhà).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Đúng loại | Mỗi trang là một trong bốn: bài học, hướng dẫn làm việc, tra cứu, giải thích | Đọc câu đầu, hỏi "người đọc đang cần gì" | [Diátaxis](https://diataxis.fr/) |
| Làm theo được | Người mới làm từ đầu đến cuối mà không hỏi | Quan sát một người thật | Đề xuất |
| Ví dụ chạy được | Lệnh và mã trong tài liệu chạy trong CI | Trích ra và chạy | Đề xuất |
| Liên kết sống | 0 liên kết nội bộ hỏng | [lycheeverse/lychee](../16-docs-tools/README.md#ch-lychee) | Đề xuất |
| Còn đúng | Có ngày kiểm, phiên bản, người chịu trách nhiệm | Lịch rà | Đề xuất |
| Chữ Việt sạch | NFC, một kiểu bỏ dấu, thuật ngữ thống nhất | [vale-cli/vale](../16-docs-tools/README.md#factory-docs-executable-2026-11-04) với bảng thuật ngữ riêng | [UAX #15](https://www.unicode.org/reports/tr15/) |

## Làm theo thứ tự

### Viết tài liệu

1. **Ghi tên việc** của người đọc bằng động từ: "Khôi phục cơ sở dữ liệu", không phải "Về cơ sở dữ liệu".
2. **Trả lời ngay đầu trang**, giải thích sau.
3. **Tự làm theo từng bước** trên máy sạch rồi mới viết. Ghi kết quả mong đợi sau mỗi bước.
4. **Nêu chỗ hay hỏng** và cách nhận ra.
5. **Cắt một phần ba.** Câu ngắn, một ý, từ thường ngày.
6. **Đặt cạnh mã**, đổi mã thì đổi tài liệu trong cùng PR.

### Học một chủ đề

1. Chọn **một** khóa hoặc sách chính và một dự án thật của mình.
2. Đoán trước, làm thử, rồi mới xem lời giải.
3. Tự làm lại từ trang trắng sau vài ngày.
4. Dùng AI để hỏi ngược và chấm bài, không để làm hộ.
5. Viết lại điều đã hiểu cho người khác. Chỗ không viết được là chỗ chưa hiểu.

### Danh sách chọn lọc

Mỗi mục nói rõ dùng khi nào, không dùng khi nào, license và ngày kiểm. Xóa mục chết. Danh sách 30 mục có nhận xét hữu ích hơn 500 đường dẫn. Kho này ghi mức bằng chứng theo [METHOD](../METHOD.md).

### Nội dung cho Việt Nam

Số điện thoại, địa chỉ hành chính, ngày tháng, tiền tệ và tên người có quy tắc riêng; dùng thư viện như [google/libphonenumber](../18-vietnam-community/README.md#factory-vietnam-product-2026-11-04) thay cho biểu thức tự viết. Văn bản luật: dẫn số hiệu, ngày hiệu lực, tình trạng sửa đổi từ nguồn chính thức. [mhfed/vn-law-check](../18-vietnam-community/README.md#4e-hồ-sơ-mhfedvn-law-check-skill-audit-pháp-lý-website-và-mobile-app-theo-luật-việt-nam-20252026-link-người-dùng-gửi-đọc-mã-3112026) chỉ hỗ trợ tra, không thay tư vấn pháp lý.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Trang tài liệu | [meta/docusaurus](../16-docs-tools/README.md#ch-docusaurus) | |
| Kiểm Markdown | [DavidAnson/markdownlint](../16-docs-tools/README.md#ch-markdownlint) | |
| Sơ đồ trong văn bản | [mermaid-js/mermaid](../16-docs-tools/README.md#ch-mermaid) | Một sơ đồ một ý |
| In PDF đẹp từ mã | [typst/typst](../16-docs-tools/README.md#anhkysuai-2026-11-23-typst) | |
| Tài liệu thư viện cho agent | [upstash/context7](../16-docs-tools/README.md#docs-version-trust-2026-11-02) | |
| Học bằng cách tự dựng | [codecrafters-io/build-your-own-x](../08-awesome-lists-learning/README.md#5b-kiểm-ảnh-codecrafters-iobuild-your-own-x-license-thật-nhịp-bảo-trì-và-link-chết-ảnh-trang-repo-người-dùng-gửi-3112026) | |
| Bài tập có chấm | [exercism/python](../08-awesome-lists-learning/README.md#exercism-python-factory) | |

## Sai hay gặp

- Trộn bài học với tra cứu, người mới lạc, người cũ bực.
- AI viết trơn tru về tính năng không tồn tại.
- Ảnh chụp màn hình thay cho lệnh, lỗi thời sau một bản cập nhật.
- Sưu tầm khóa học thay cho học.
- Ghi "cập nhật thường xuyên" mà không có ngày.

## Câu giao việc

> Viết hướng dẫn "[việc]" cho [ai], họ đã biết [gì]. Chỉ dùng thông tin trong repo; điều không thấy thì ghi "chưa rõ" và liệt kê cuối bài. Chạy từng lệnh ở môi trường sạch và dán kết quả thật. Tối đa [600] từ. Sau đó đóng vai người mới, chỉ ra 3 chỗ dễ kẹt rồi sửa.

## Nguồn và giới hạn

Diátaxis và UAX #15 đọc ngày 27/12/2026. Chi tiết: [mục 16](../16-docs-tools/README.md), [mục 08](../08-awesome-lists-learning/README.md), [mục 18](../18-vietnam-community/README.md).
