# Cách làm tốt nhất cho từng nhóm

Mỗi nhóm một trang ngắn: thế nào là đạt, làm theo thứ tự nào, công cụ tối thiểu, lỗi hay gặp, và câu giao việc chép dùng ngay. Phủ đủ 72 hạng mục của [catalog](../catalog/README.md). Viết ngày 27/12/2026.

**Không có cách làm hoàn hảo cho mọi hoàn cảnh.** Mục tiêu ở đây là kết quả *kiểm chứng được*: biết nó đạt tới đâu, còn thiếu gì, và khi nào nên dừng.

> **Muốn xem nhanh:** [bảng quy trình](bang-tong-hop.md) có một dòng cho mỗi nhóm và mỗi hạng mục, từ chuẩn bị, bắt đầu, làm, kiểm, bàn giao tới theo dõi.
>
> **Để AI tự làm theo:** cài [skill tổng](../skills/README.md) của nhóm đó.
>
> **Làm một việc cụ thể:** xem [trang tách theo loại việc](#trang-tách-theo-loại-việc).

## Trang tách theo loại việc

27 trang, 394 loại việc, phủ cả 72 hạng mục. Mỗi loại đi đủ: chuẩn bị, bắt đầu từ, làm, đạt khi, bàn giao, theo dõi, và lỗi hay gặp.

| Trang | Số loại việc | Ví dụ | Hạng mục |
|---|---|---|---|
| [Frontend](01-frontend-chi-tiet.md) | 18 | form, bảng lớn, tốc độ, SEO, kiểm thử | `frontend` |
| [Mẫu trang, AI sinh giao diện, đa ngôn ngữ](01-mau-ngon-ngu-chi-tiet.md) | 13 | chọn mẫu, dựng từ ảnh, tách chuỗi, dấu tiếng Việt | `layout-template` `ai-ui-generator` `localization` |
| [App di động](01-mobile-chi-tiet.md) | 11 | chọn cách làm, thông báo, lên App Store và Google Play | `mobile` |
| [Thiết kế giao diện](01-thiet-ke-chi-tiet.md) | 15 | phong cách, màu, chữ, dashboard, Figma | `design-skill` `design-tool` `ui-library` `agentic-ui` |
| [Motion và video](02-motion-video-chi-tiet.md) | 15 | kịch bản, dựng bằng mã, phụ đề, chuyển động UI | `animation-library` `motion-design` `video-engine` `agentic-video` |
| [Giọng nói, ảnh, thị giác máy](03-giong-noi-hinh-anh-chi-tiet.md) | 13 | chép lời, đọc tiếng Việt, tạo ảnh, kiểm lỗi bằng camera | `speech` `image-gen` `computer-vision` |
| [Dùng AI viết phần mềm](04-agent-code-chi-tiet.md) | 15 | tệp luật, skill, sửa lỗi, chạy song song, review | `coding-agent` `agent-workspace` `harness-pack` `plugin-marketplace` `spec-driven` `code-review` `codebase-knowledge` `context-optimization` |
| [Vòng lặp agent](04-vong-lap-chi-tiet.md) | 12 | điều kiện dừng, kế hoạch trên đĩa, chọn công cụ trả phí | `pattern-loop` `reasoning-skill` `coding-tool-commercial` `autonomous-agent-history` |
| [Xây agent](05-agent-chi-tiet.md) | 16 | công cụ, MCP, bộ nhớ, trình duyệt, cô lập mã | `agent-framework` `personal-agent` `protocol` `agent-memory` `llm-gateway` `browser-agent` `sandbox` |
| [Prompt và đánh giá AI](06-danh-gia-chi-tiet.md) | 13 | bộ ca, cách chấm, RAG, agent, chọn model, ghi vết | `prompt` `eval-observability` |
| [Hỏi đáp trên tài liệu](07-rag-chi-tiet.md) | 17 | cắt đoạn, tìm lai, quyền, đọc bản scan, bảng | `rag` `vector-db` `document-intelligence` |
| [Backend](08-backend-chi-tiet.md) | 18 | đăng nhập, thanh toán, hàng đợi, migration | `backend` |
| [Dữ liệu](08-data-chi-tiet.md) | 18 | nạp, kiểm, chỉ số, dashboard, dự báo | `data` |
| [Bảo mật](09-bao-mat-chi-tiet.md) | 17 | phân quyền, vá thư viện, tiêm lệnh, bị lộ | `security` |
| [Bảng kiểm, luật thành mã, dịch ngược](09-kiem-soat-chi-tiet.md) | 16 | ASVS, viết luật và ca từ chối, đọc mẫu lạ | `checklist` `policy-as-code` `reverse-engineering` |
| [Kiểm thử](10-kiem-thu-chi-tiet.md) | 15 | cổng CI, E2E, kiểm tải, so ảnh, test chập chờn | `quality-gate` |
| [Devops](11-devops-chi-tiet.md) | 17 | CI, image, máy chủ, backup, sự cố | `devops` |
| [Quản lý dự án và hỗ trợ khách](12-du-an-ho-tro-chi-tiet.md) | 9 | chia việc, bảng Kanban, hộp thư chung, SLA | `project-management` |
| [Tự động hóa](12-tu-dong-hoa-chi-tiet.md) | 13 | việc theo lịch, n8n, duyệt nhiều cấp, hóa đơn, email | `workflow-automation` `durable-execution` `low-code` `scheduling` |
| [Huấn luyện, phục vụ mô hình](13-mo-hinh-chi-tiet.md) | 12 | chạy tại máy, nén, phục vụ, dữ liệu, LoRA | `model-training` `data-curation` `inference` |
| [CAD, bản đồ, mô phỏng](14-cad-ban-do-chi-tiet.md) | 17 | mô hình tham số, IFC, VN-2000, ảnh bay, kiểm lưới | `cad-bim` `geospatial` `simulation` |
| [Chất lượng và nhà xưởng](14-xuong-chat-luong-chi-tiet.md) | 14 | MSA, biểu đồ kiểm soát, OEE, truy xuất, bảo trì | `quality-mgmt` `manufacturing` |
| [Sản phẩm, đo lường, cờ tính năng](15-san-pham-chi-tiet.md) | 15 | phỏng vấn, phễu, thử nghiệm A/B, bật dần | `product-research` `product-analytics` `feature-management` |
| [Tài liệu](16-docs-chi-tiet.md) | 13 | README, hướng dẫn, tài liệu cho agent, sơ đồ, PDF | `docs` |
| [Học tập](16-hoc-tap-chi-tiet.md) | 11 | ngôn ngữ, nghề, phỏng vấn, chọn tài nguyên | `learning` `awesome-list` |
| [Tiếng Việt và dữ liệu Việt Nam](16-viet-nam-chi-tiet.md) | 15 | chuẩn hóa dấu, tìm không dấu, địa chỉ, số tiền, repo nhà | `vietnam` `own-repo` |
| [Ứng dụng máy tính và truy cập từ xa](17-ung-dung-chi-tiet.md) | 16 | chụp màn hình, mật khẩu, đồng bộ, điều khiển máy, trang chủ dịch vụ | `desktop-utility` `app-launcher` `remote-access` |

## Bảy điều chung cho mọi nhóm

1. **Chốt cách kiểm trước khi làm.** Không đo được thì chưa bắt đầu.
2. **Dùng dữ liệu thật của mình**, có ca khó và ca phải từ chối.
3. **Làm phương án đơn giản nhất trước** để có mốc so.
4. **Làm một lát nhỏ cho đạt** rồi mới nhân ra.
5. **Đổi một thứ mỗi lần**, đo lại, giữ cái thắng.
6. **Người làm không tự duyệt.** Ngữ cảnh mới hoặc người khác kiểm, và phát hiện phải tái hiện được.
7. **Lỗi lặp lại thì thành hàng rào máy**, không thành lời dặn.

## Chọn nhóm

| Nhóm | Dùng khi | Hạng mục trong catalog |
|---|---|---|
| [01 Giao diện web và app](01-giao-dien-web-app.md) | Làm màn hình, component, app di động, đa ngôn ngữ | `design-skill` `design-tool` `ui-library` `layout-template` `ai-ui-generator` `agentic-ui` `frontend` `mobile` `localization` |
| [02 Motion và video](02-motion-video.md) | Video, hoạt ảnh, motion trong UI | `animation-library` `motion-design` `video-engine` `agentic-video` |
| [03 Giọng nói, ảnh, thị giác máy](03-giong-noi-hinh-anh.md) | Chép lời, đọc, tạo ảnh, nhận diện | `speech` `image-gen` `computer-vision` |
| [04 Dùng AI viết phần mềm](04-agent-viet-code.md) | Giao việc code cho agent, chọn skill | `coding-agent` `coding-tool-commercial` `agent-workspace` `harness-pack` `plugin-marketplace` `spec-driven` `code-review` `codebase-knowledge` `context-optimization` `pattern-loop` `reasoning-skill` |
| [05 Xây agent](05-xay-agent.md) | Làm agent, MCP, bộ nhớ, điều khiển trình duyệt | `agent-framework` `personal-agent` `autonomous-agent-history` `protocol` `agent-memory` `llm-gateway` `browser-agent` `sandbox` `remote-access` |
| [06 Prompt và đánh giá AI](06-prompt-danh-gia-ai.md) | Biết thay đổi nào làm AI tốt lên | `prompt` `eval-observability` |
| [07 RAG và tài liệu](07-rag-tai-lieu.md) | Hỏi đáp trên tài liệu, OCR, bảng | `rag` `vector-db` `document-intelligence` |
| [08 Backend và dữ liệu](08-backend-du-lieu.md) | API, CSDL, migration, báo cáo | `backend` `data` |
| [09 Bảo mật](09-bao-mat.md) | Phân quyền, rà lỗ hổng, bí mật | `security` `policy-as-code` `checklist` `reverse-engineering` |
| [10 Kiểm thử](10-kiem-thu.md) | Test và cổng CI | `quality-gate` |
| [11 Phát hành và vận hành](11-phat-hanh-van-hanh.md) | Triển khai, giám sát, backup | `devops` `feature-management` |
| [12 Tự động hóa](12-tu-dong-hoa.md) | Quy trình lặp, lịch, hàng đợi | `workflow-automation` `durable-execution` `low-code` `scheduling` `project-management` |
| [13 Huấn luyện và phục vụ mô hình](13-huan-luyen-phuc-vu-model.md) | Tinh chỉnh, lọc dữ liệu, chạy model | `model-training` `data-curation` `inference` |
| [14 Kỹ thuật và công nghiệp](14-ky-thuat-cong-nghiep.md) | CAD, BIM, bản đồ, QMS, xưởng | `cad-bim` `geospatial` `simulation` `quality-mgmt` `manufacturing` |
| [15 Sản phẩm, đo lường, SEO](15-san-pham-tang-truong.md) | Tìm nhu cầu, thử nghiệm, được tìm thấy | `product-research` `product-analytics` |
| [16 Tài liệu và học tập](16-tai-lieu-hoc-tap.md) | Viết hướng dẫn, học, tuyển danh sách | `docs` `learning` `awesome-list` `vietnam` `own-repo` |
| [17 Ứng dụng có sẵn, tự host](17-ung-dung-co-san.md) | Chọn công cụ dùng ngay | `desktop-utility` `app-launcher` |

## Đường đi cho một sản phẩm phần mềm

[15](15-san-pham-tang-truong.md) tìm nhu cầu → [01](01-giao-dien-web-app.md) thiết kế một màn → [04](04-agent-viet-code.md) dựng cách làm với agent → [08](08-backend-du-lieu.md) dữ liệu → [10](10-kiem-thu.md) và [09](09-bao-mat.md) cổng kiểm → [11](11-phat-hanh-van-hanh.md) phát hành → quay lại 15. Có tính năng AI thì thêm [06](06-prompt-danh-gia-ai.md) trước [05](05-xay-agent.md) hoặc [07](07-rag-tai-lieu.md).

## Đọc các trang này thế nào

- Cột **Căn cứ** ghi liên kết khi ngưỡng lấy từ nguồn đó. Ghi **"Đề xuất"** nghĩa là kinh nghiệm tổng hợp hoặc điểm xuất phát, chưa được đo ở đây: hãy đo lại trên dự án của bạn.
- Công cụ dẫn về hồ sơ trong kho. Kho **chưa cài hay so tốc độ** chúng; "chọn" nghĩa là nên thử trước, không phải đã chứng minh là tốt nhất.
- Kiểm lại license và phiên bản trước khi dùng. Muốn đi sâu một công cụ: [PLAYBOOK](../PLAYBOOK.md). Chuẩn và quy định: [STANDARDS](../STANDARDS.md).
