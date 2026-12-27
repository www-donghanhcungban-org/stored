# Tuân thủ: luật Việt Nam, GDPR, PCI DSS, ISO, SBOM

Kết quả là bảng câu hỏi có bằng chứng cho người có thẩm quyền, **không phải ý kiến pháp lý**. Căn cứ dưới đây đọc từ các repo nguồn, chưa mở lại văn bản gốc. Trước khi đưa vào báo cáo, mở bản gốc trên Công báo hoặc vbpl.vn và ghi ngày.

## Mục lục

- [Cách rà](#cách-rà)
- [Luật Việt Nam](#luật-việt-nam)
- [GDPR](#gdpr)
- [PCI DSS](#pci-dss)
- [ISO và chứng nhận](#iso-và-chứng-nhận)
- [SBOM](#sbom)

## Cách rà

1. **Phân loại trước, mở luật sau.** Trang tĩnh, không form, không mã theo dõi: một dòng kết luận là đủ. Có form hoặc theo dõi: phần dữ liệu cá nhân. Có bán hàng: thêm thương mại điện tử, người tiêu dùng. Có tài khoản và nhiều người dùng: rà đủ.
2. **Dò trong mã, đừng hỏi điều tự thấy được:** form, SDK theo dõi, cổng thanh toán, chatbot, vùng đặt máy chủ, quyền app xin.
3. **Mở trình duyệt xem yêu cầu mạng trước khi bấm đồng ý.** Có thư viện xin đồng ý không có nghĩa là mã theo dõi chờ đồng ý.
4. Mỗi dòng: nghĩa vụ → điều khoản → hiện trạng `tệp:dòng` hoặc ảnh → kết luận → người trả lời phần còn lại.
5. "Không tìm thấy" chỉ được ghi là "chưa tìm thấy trong … đã xem", không nâng thành vi phạm.
6. Việc sửa được trong mã lên trước; hồ sơ, thủ tục gom ở cuối. Không dọa bằng mức phạt; nêu mức phạt chỉ khi có bằng chứng chắc và đã mở văn bản xử phạt.

## Luật Việt Nam

Trí nhớ của AI thường dừng ở văn bản cũ. Trạng thái theo mhfed/vn-law-check (cập nhật 21/11/2026):

| Lĩnh vực | Đang áp dụng | Đã thay, đừng dẫn |
|---|---|---|
| Dữ liệu cá nhân | Luật 91/2025/QH15 và NĐ 356/2025, từ 01/01/2026 | NĐ 13/2023 |
| Xử phạt dữ liệu cá nhân, an ninh mạng | NĐ 330/2026, từ 19/08/2026 | |
| Xử phạt lĩnh vực dữ liệu (Luật Dữ liệu 60/2024) | NĐ 363/2026, từ 11/11/2026; không áp cho hành vi đã thuộc NĐ 330 | |
| Thương mại điện tử | Luật 122/2025/QH15 và NĐ 248/2026, từ 01/07/2026 | NĐ 52/2013, NĐ 85/2021; có chuyển tiếp tới 30/06/2027 cho nền tảng đã đăng ký |
| An ninh mạng | Luật 116/2025/QH15 từ 01/07/2026, NĐ 333/2026 | Luật An ninh mạng 2018, Luật An toàn thông tin mạng 2015 |
| Trí tuệ nhân tạo | Luật 134/2025/QH15 từ 01/03/2026, NĐ 142/2026 | |

Chỗ hay kết luận sai:

- Hộ kinh doanh, doanh nghiệp siêu nhỏ được miễn một số hồ sơ, nhưng **không** được miễn hồ sơ chuyển dữ liệu ra nước ngoài (khoản 2 Điều 20). Máy chủ, cơ sở dữ liệu, API AI đặt ở nước ngoài đều cần xét.
- Miễn trừ mất khi trực tiếp xử lý dữ liệu nhạy cảm, kinh doanh dịch vụ xử lý dữ liệu, hoặc đạt từ 100.000 chủ thể **tính tích lũy**, không phải số người dùng đang hoạt động.
- **Sự cố dữ liệu: báo cơ quan chuyên trách chậm nhất 72 giờ từ lúc phát hiện**, khi vi phạm có thể gây hại cho chủ thể hoặc an ninh, trật tự (khoản 1 Điều 23 Luật 91/2025). Phải báo **cả người bị ảnh hưởng**, cũng trong 72 giờ, khi lộ dữ liệu vị trí, sinh trắc học (Điều 29 NĐ 356/2025), hoặc dữ liệu nhạy cảm trong tài chính, ngân hàng, thông tin tín dụng (khoản 3 Điều 8). Hộ kinh doanh và siêu nhỏ cũng không được miễn.
- Hồ sơ chuyển dữ liệu ra nước ngoài gửi trong 60 ngày từ lần chuyển đầu tiên (khoản 2 Điều 20); ca miễn nằm ở khoản 6 Điều 20: có dữ liệu **người lao động của mình** lưu trên đám mây, không có dữ liệu khách hàng.
- Doanh nghiệp nhỏ và khởi nghiệp được chọn chưa làm Điều 21, 22 và khoản 2 Điều 33 trong 5 năm từ 01/01/2026 (khoản 2 Điều 38), với cùng các trường hợp mất miễn trừ ở trên.
- Mức phạt trong NĐ 330/2026 phần dữ liệu cá nhân là cho tổ chức; cá nhân và hộ kinh doanh bằng một nửa. Mức theo phần trăm doanh thu chỉ áp cho vi phạm chuyển dữ liệu ra nước ngoài.
- Đồng ý phải tách theo mục đích, không tích sẵn, im lặng không phải là đồng ý, và **lưu lại được** ai đồng ý nội dung nào lúc nào.
- Hạn trả lời yêu cầu của chủ thể **ngắn hơn GDPR** (Điều 5 NĐ 356/2025): phản hồi trong 2 ngày làm việc; rút đồng ý, hạn chế, phản đối xử lý 15 ngày; xem, sửa, cung cấp 10 ngày; xóa 20 ngày. Phải nhờ bên xử lý hoặc bên thứ ba thì lần lượt là 20, 15, 30 ngày. Gia hạn một lần, có nêu lý do.
- Ô đồng ý chỉ xét ở form thu dữ liệu mới, không xét ở đăng nhập, tìm kiếm.
- Chatbot: người dùng phải biết đang nói với AI. Tin nhắn họ gõ có thể là dữ liệu cá nhân gửi cho bên thứ ba.
- Soạn chính sách riêng tư: viết từ danh sách dữ liệu thật dò được trong mã. Chép mẫu có mục không đúng thực tế là tạo thêm lỗi.

## GDPR

- Áp dụng khi nhắm tới hoặc theo dõi người ở EU, kể cả khi công ty ở Việt Nam. Hỏi: có giá bằng euro, tiếng châu Âu, quảng cáo ở đó không.
- Mỗi hoạt động xử lý gắn **một** căn cứ pháp lý chính. "Đồng ý" không phải căn cứ mặc định: giao hàng dùng hợp đồng, hóa đơn dùng nghĩa vụ pháp lý.
- Bí danh hóa vẫn là dữ liệu cá nhân; chỉ ẩn danh không đảo ngược mới thoát.
- Xóa theo yêu cầu phải tới cả bản sao lưu, kho phân tích, nhật ký, chỉ mục tìm kiếm, bên xử lý. Chạy thử một yêu cầu giả từ đầu đến cuối.
- Mốc: trả lời yêu cầu trong một tháng; báo cơ quan giám sát trong 72 giờ kể từ khi biết sự cố. Đề xuất kéo mốc 72 giờ thành 96 giờ (gói Digital Omnibus, 11/2025) tới 12/2026 vẫn chưa thành luật, chưa dùng.

## PCI DSS

Mục tiêu đầu tiên là **thu hẹp phạm vi**: dùng trang hoặc khung nhập thẻ của nhà cung cấp để số thẻ không chạm máy chủ mình.

- Không lưu CVV, dữ liệu dải từ, PIN sau khi cấp phép, kể cả đã mã hóa.
- Dò số thẻ lọt vào nhật ký, công cụ báo lỗi, ghi màn hình phiên, thư hỗ trợ, bản sao lưu.
- Bản hiện hành theo nguồn là 4.0.1; các yêu cầu có hạn sau đã bắt buộc từ 31/03/2025.
- Trang **nhúng khung thẻ** vẫn có phần của mình: liệt kê từng script, lý do, cách biết nó bị đổi, hoặc lấy xác nhận từ nhà cung cấp thanh toán là trang chống được tấn công bằng script (điều kiện của SAQ A). **Chuyển hướng hẳn** sang trang của họ thì điều kiện này không áp.
- Loại tự đánh giá (SAQ) và cấp do ngân hàng hoặc nhà cung cấp thanh toán xác nhận, không tự chọn.

## ISO và chứng nhận

- Không chép câu chữ điều khoản ISO vào repo hay prompt: có bản quyền. Ghi số điều và mô tả quy trình của mình.
- Tổ chức được **chứng nhận**; phòng thử nghiệm được **công nhận**. "Chứng nhận ISO 17025" là sai loại.
- Chứng chỉ chỉ phủ đúng pháp nhân, địa điểm, hoạt động ghi trên đó. Khách hỏi thì gửi phạm vi, không gửi logo.
- Đủ số lượng tài liệu không có nghĩa là đủ. Mỗi lĩnh vực lấy vài hồ sơ thật và ghi đã lấy mẫu gì, chưa lấy gì.
- Tên báo cáo: "Bản nháp rà bằng chứng để người có thẩm quyền xem". Không dùng "báo cáo tuân thủ" hay "sẵn sàng đánh giá".

## SBOM

- Hỏi bên nhận muốn định dạng nào. Mặc định CycloneDX cho việc lỗ hổng, SPDX khi trọng tâm là giấy phép.
- Sinh từ **ảnh hoặc gói đã dựng**, không chỉ từ thư mục mã: `syft <ảnh>@sha256:… -o cyclonedx-json=app.cdx.json`.
- Lưu theo từng bản phát hành, quét lại bản đã lưu khi dữ liệu lỗ hổng cập nhật: `grype sbom:app.cdx.json`. Không cần dựng lại.
- Kiểm có dùng được không: chọn một thư viện, hỏi "bản nào đang chạy có nó". Trả lời trong 10 phút (đề xuất) là đạt.
- Mã chép tay vào repo và thư viện liên kết tĩnh thường không hiện trong bản kê. Ghi phần thiếu.
