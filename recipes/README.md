# Cách làm tốt nhất cho từng nhóm

Mỗi nhóm một trang ngắn: thế nào là đạt, làm theo thứ tự nào, công cụ tối thiểu, lỗi hay gặp, và câu giao việc chép dùng ngay. Phủ đủ 72 hạng mục của [catalog](../catalog/README.md). Viết ngày 27/12/2026.

**Không có cách làm hoàn hảo cho mọi hoàn cảnh.** Mục tiêu ở đây là kết quả *kiểm chứng được*: biết nó đạt tới đâu, còn thiếu gì, và khi nào nên dừng.

> **Muốn xem nhanh:** [bảng quy trình](bang-tong-hop.md) có một dòng cho mỗi nhóm và mỗi hạng mục, từ chuẩn bị, bắt đầu, làm, kiểm, bàn giao tới theo dõi.
>
> **Năm hạng mục rộng đã tách chi tiết:** [frontend theo 18 loại việc](01-frontend-chi-tiet.md), [backend theo 18 loại việc](08-backend-chi-tiet.md), [dữ liệu theo 18 loại việc](08-data-chi-tiet.md), [bảo mật theo 17 loại việc](09-bao-mat-chi-tiet.md) và [devops theo 17 loại việc](11-devops-chi-tiet.md).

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
