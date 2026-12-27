# 28 · Product Discovery, UX Research & Experimentation

Từ vấn đề người dùng đến quyết định sản phẩm có bằng chứng. Ngày đọc **2026-11-02**: đã đọc README/LICENSE, workflow kiểm và các file triển khai dẫn trong hồ sơ; **chưa triển khai dịch vụ, bắt gói SDK hoặc chạy thí nghiệm người dùng**.

## 1. Chuỗi quyết định trước khi chọn công cụ

| Câu hỏi | Phương pháp / công cụ | Bằng chứng cần giữ |
|---|---|---|
| Người dùng đang gặp khó ở đâu? | Phỏng vấn, quan sát công việc, khảo sát có mục tiêu | Tuyển mẫu, consent, ghi nhận ẩn danh, phân biệt quan sát với diễn giải |
| Giải pháp có dễ dùng? | Prototype + usability test theo tác vụ | Completion, lỗi, thời gian, hỗ trợ cần dùng; người dùng đích và người khuyết tật |
| Hành vi thực tế thế nào? | PostHog/funnel/cohort; replay khi cần | Event dictionary, mẫu số, identity, phiên bản tracking, tỷ lệ thiếu event |
| Thay đổi có tạo tác động? | GrowthBook/experiment engine + assignment/exposure log | Hypothesis, randomization unit, sample size/MDE, guardrails, SRM |
| Phát hành có kiểm soát? | Unleash/feature flags | Rollout, kill switch, owner/expiry, rollback đã diễn tập |
| Vì sao người dùng bỏ cuộc? | Formbricks + replay đã che dữ liệu | Ngữ cảnh khảo sát, selection bias, giới hạn capture và retention |

[Mục 06](../06-ui-ux-design/README.md) kiểm chất lượng UI; [07](../07-eval-observability/README.md) kiểm AI; mục này kiểm **người dùng có hoàn thành công việc tốt hơn không**. Chỉ số model tốt hơn chưa đủ để kết luận sản phẩm tốt hơn.

## 2. Hồ sơ công cụ

### PostHog

| Thuộc tính | Giá trị |
|---|---|
| Repo | [PostHog/posthog](https://github.com/PostHog/posthog) |
| Snapshot | 40,593★, chưa archive (GitHub API, 2026-11-02); HEAD `1df14a1b82c7` ngày 2026-11-02 |
| License | MIT (core); proprietary (ee); [file thật](https://github.com/PostHog/posthog/blob/1df14a1b82c7a24e0a4a0d19b7c708c9e76ee9a5/LICENSE) |
| Bằng chứng | [Triển khai/đặc tả](https://github.com/PostHog/posthog/blob/1df14a1b82c7a24e0a4a0d19b7c708c9e76ee9a5/products/feature_flags/backend/models/feature_flag.py); [CI tại cùng commit](https://github.com/PostHog/posthog/tree/1df14a1b82c7a24e0a4a0d19b7c708c9e76ee9a5/.github/workflows); đọc mã/đặc tả, chưa chạy |

Nền tảng analytics/replay/flags/experiments. Model feature flag có validation cho variants và eligibility; kết hợp hành vi và thử nghiệm, nhưng không thay thiết kế nghiên cứu hay metric contract.

**Tích hợp và giới hạn:** README chỉ hướng tự host hobby và không bảo đảm hỗ trợ deployment mở. LICENSE loại ee; kiểm feature/tài nguyên theo edition. SDK/capture endpoint/retention cần audit riêng; không suy self-host thành mọi dữ liệu không rời mạng.

### GrowthBook

| Thuộc tính | Giá trị |
|---|---|
| Repo | [growthbook/growthbook](https://github.com/growthbook/growthbook) |
| Snapshot | 8,556★, chưa archive (GitHub API, 2026-11-02); HEAD `0553a68def70` ngày 2026-10-30 |
| License | MIT (core); GrowthBook Enterprise License (enterprise dirs); [file thật](https://github.com/growthbook/growthbook/blob/0553a68def700abbcaaca8f5096da913f197804c/LICENSE) |
| Bằng chứng | [Triển khai/đặc tả](https://github.com/growthbook/growthbook/blob/0553a68def700abbcaaca8f5096da913f197804c/packages/sdk-js/src/GrowthBook.ts); [CI tại cùng commit](https://github.com/growthbook/growthbook/tree/0553a68def700abbcaaca8f5096da913f197804c/.github/workflows); đọc mã/đặc tả, chưa chạy |

SDK có trackingCallback/onFeatureUsage và state assignment; code trả sớm khi thiếu callback. Do đó chọn biến thể và ghi exposure thành công là hai việc phải kiểm riêng. CI có test thống kê và backend/frontend.

**Tích hợp và giới hạn:** SDK + event/warehouse/analysis; kiểm stable subject ID, sticky assignment và callback dedupe. Một flag được bật không chứng minh tác động có ý nghĩa; enterprise backend/frontend/shared là license riêng.

### Formbricks

| Thuộc tính | Giá trị |
|---|---|
| Repo | [formbricks/formbricks](https://github.com/formbricks/formbricks) |
| Snapshot | 13,211★, chưa archive (GitHub API, 2026-11-02); HEAD `76b05fb98dd8` ngày 2026-11-02 |
| License | AGPL-3.0 (core); MIT (SDKs); proprietary (ee); [file thật](https://github.com/formbricks/formbricks/blob/76b05fb98dd870000d820ad8a27527e483dcfbb0/LICENSE) |
| Bằng chứng | [Triển khai/đặc tả](https://github.com/formbricks/formbricks/blob/76b05fb98dd870000d820ad8a27527e483dcfbb0/apps/web/lib/response/service.ts); [CI tại cùng commit](https://github.com/formbricks/formbricks/tree/76b05fb98dd870000d820ad8a27527e483dcfbb0/.github/workflows); đọc mã/đặc tả, chưa chạy |

Khảo sát link/web/in-app phục vụ phản hồi có ngữ cảnh. Service response giữ status finished, language, contact/meta và file upload; phân tích cần tách đáp án hoàn thành, bỏ dở và selection bias.

**Tích hợp và giới hạn:** SDK/API/export nối kho dữ liệu; hạn chế PII/file upload, consent và retention. LICENSE tách core, SDK và ee; không suy nhãn AGPL toàn repo hay mọi feature tự host đều miễn phí.

### OpenReplay

| Thuộc tính | Giá trị |
|---|---|
| Repo | [openreplay/openreplay](https://github.com/openreplay/openreplay) |
| Snapshot | 13,087★, chưa archive (GitHub API, 2026-11-02); HEAD `9f1dcebfa5bd` ngày 2026-10-30 |
| License | AGPL-3.0 (default); MIT (một số thư mục); proprietary (ee); [file thật](https://github.com/openreplay/openreplay/blob/9f1dcebfa5bd98967c902b77b8fe7ed120ab5b2b/LICENSE) |
| Bằng chứng | [Triển khai/đặc tả](https://github.com/openreplay/openreplay/blob/9f1dcebfa5bd98967c902b77b8fe7ed120ab5b2b/tracker/tracker/src/main/app/sanitizer.ts); [CI tại cùng commit](https://github.com/openreplay/openreplay/tree/9f1dcebfa5bd98967c902b77b8fe7ed120ab5b2b/.github/workflows); đọc mã/đặc tả, chưa chạy |

Session replay có sanitizer cho DOM. Mã default privateMode=false, obscureTextEmails=true và obscureTextNumbers=false; cơ chế masking tồn tại không đồng nghĩa mọi nội dung mặc định đã che.

**Tích hợp và giới hạn:** Bật private mode/masking có kiểm bằng dữ liệu giả; xét input, DOM/shadow DOM, URL/network/plugin và quyền xem replay. LICENSE nhiều lớp; chưa bắt gói hay đánh giá capture end-to-end.

### Unleash

| Thuộc tính | Giá trị |
|---|---|
| Repo | [Unleash/unleash](https://github.com/Unleash/unleash) |
| Snapshot | 13,924★, chưa archive (GitHub API, 2026-11-02); HEAD `92cf79aad5d1` ngày 2026-11-02 |
| License | AGPL-3.0; [file thật](https://github.com/Unleash/unleash/blob/92cf79aad5d18e04cf72909e31f9b35a7840c355/LICENSE) |
| Bằng chứng | [Triển khai/đặc tả](https://github.com/Unleash/unleash/blob/92cf79aad5d18e04cf72909e31f9b35a7840c355/src/lib/features/playground/feature-evaluator/strategy/unknown-strategy.ts); [CI tại cùng commit](https://github.com/Unleash/unleash/tree/92cf79aad5d18e04cf72909e31f9b35a7840c355/.github/workflows); đọc mã/đặc tả, chưa chạy |

Feature management/rollout có SDK và strategy evaluation. Playground báo incomplete/unknown với custom strategy không thể đánh giá offline; trạng thái này không được đổi thành passed.

**Tích hợp và giới hạn:** SDK/server flag evaluation cần identity/context consistent, fallback khi mất server và kill switch. Server AGPL; edition Enterprise và license SDK kiểm riêng. Flag là cơ chế rollout, không thay authorization hoặc bằng chứng nhân quả.

## 3. Chuẩn phương pháp và cổng quyết định

Hướng dẫn gốc [GOV.UK: lập kế hoạch nghiên cứu](https://www.gov.uk/service-manual/user-research/plan-user-research-for-your-service) yêu cầu nghiên cứu theo người dùng/tác vụ thực tế. [Đo thành công dịch vụ](https://www.gov.uk/service-manual/measuring-success/measuring-the-success-of-your-service) kết hợp metric với nghiên cứu định tính. Đây là hướng dẫn phương pháp, không phải một chứng nhận tự động cho sản phẩm.

[Microsoft Research: trước thí nghiệm](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/) và [sau thí nghiệm](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/) là nguồn cho data quality/guardrails và kiểm SRM. Phần vận dụng dưới đây là tiêu chí đề xuất của kho:

1. **Trước thu dữ liệu:** nêu quyết định cần đưa ra, phân khúc người dùng, metric chính và guardrails; chọn đúng đơn vị randomization (user/account/team). Phân tích power/MDE trước; lưu chính sách dừng và phương pháp thống kê, không nhìn p-value mỗi ngày bằng kiểm fixed-horizon rồi tự dừng khi xanh.
2. **Tracking contract:** định nghĩa event/schema/version, timestamp, event ID chống gửi trùng, subject ID và trạng thái consent. Assignment khác exposure; log việc người dùng thật sự được thấy treatment. Không gửi prompt/tài liệu/PII mặc định để làm analytics.
3. **Kiểm instrumentation:** event test, join rate, missing/duplicate event, A/A và SRM theo phương pháp đã chọn. Khác mẫu số hoặc attribution window thì không so trực tiếp hai dashboard.
4. **Khi chạy:** theo dõi crash/latency/chi phí/hỗ trợ và metric gây hại theo phân khúc; feature flag có đường tắt và kill switch. Kiểm tenant isolation và quyền xem replay, thời hạn retention/xóa dữ liệu.
5. **Khi kết luận:** báo effect size, khoảng bất định, cỡ mẫu, dữ liệu loại bỏ, ảnh hưởng guardrail và kết quả chưa đủ lực thống kê. Không có ý nghĩa thống kê không chứng minh hai phương án tương đương.
6. **Với AI:** giữ offline task eval + safety ở [07](../07-eval-observability/README.md)/[12](../12-ai-security-guardrails/README.md), bổ sung task completion/acceptance, tỷ lệ sửa tay, time-to-value, retention theo cohort, chi phí mỗi tác vụ được chấp nhận. Tách thay model khỏi thay UI khi cần biết nguyên nhân.

## 4. Stack ghép và giới hạn lựa chọn

- **Nhóm nhỏ, chưa có traffic đủ:** nghiên cứu định tính + usability + event tối thiểu; có thể dùng Formbricks. Không cần triển khai tất cả nền tảng để bắt đầu.
- **Đã có warehouse/event tốt:** GrowthBook + SDK/exposure callback + dữ liệu hiện có; test consistency giữa server/client và assignment sau login.
- **Cần điều tra hành trình:** PostHog hoặc OpenReplay tùy nhu cầu; kiểm masking bằng dữ liệu giả trước capture thật. Self-host chỉ là vị trí triển khai, chưa chứng minh mọi SDK/integration giữ dữ liệu trong mạng.
- **Cần rollout tin cậy:** Unleash + owner/expiry + kill switch; flag không thay transaction hoặc authorization. Nối với [13](../13-dev-stack-devops/README.md), [15](../15-ai-for-data/README.md), [21](../21-autonomous-workflows/README.md).

<a id="factory-2026-11-04"></a>

## 5. Nâng trần 4/11/2026: hợp đồng thử nghiệm độc lập nhà cung cấp và đo giá trị của xưởng

**Trần hiện tại:** §3 đã có A/A, SRM, exposure và metric. Khoảng thiếu là cách đưa chúng vào hợp đồng phát hành: tách flag evaluation, exposure và phân tích; đo đầu ra được khách hàng chấp nhận, không chỉ số code/PR do agent tạo. Phần metric/gate là thiết kế đề xuất, chưa chạy A/B hoặc đo ROI tại kho này.

| Lựa chọn | Khi hợp | Cần nối thêm | Giới hạn |
|---|---|---|---|
| PostHog ở §2 | Analytics/replay/flags trong cùng nền tảng | Event dictionary, consent, masking, phân quyền/retention | Tự host không tự chứng minh SDK/integration không gửi dữ liệu ngoài |
| GrowthBook ở §2 | Experiment gắn warehouse và assignment/exposure | Callback, metric model, audit query, unit randomization | Callback có trong mã chưa chứng minh event tới kho dữ liệu |
| Unleash ở §2 | Quản trị flag/rollout có owner và kill switch | Analytics/experiment engine độc lập | Flag không thay authorization hoặc bằng chứng nhân quả |
| OpenFeature + flagd dưới đây | Cần giao diện evaluation và daemon có thể thay provider | Cấu hình flag, SDK provider, exposure pipeline, phân tích thống kê | Không phải toàn bộ nền tảng A/B và không tự giải SRM/power |

<a id="flagd"></a>

### flagd: bucketing có hợp đồng, chưa phải kết luận thử nghiệm

| Thuộc tính | Giá trị |
|---|---|
| Repo / SHA / license | [open-feature/flagd](https://github.com/open-feature/flagd), `902555686f8bb1a89fe40c4b532e78c4e098110d`, Apache-2.0 |
| Kiểm chứng 2026-11-04 | `code-read`: evaluator JSON/fractional, LICENSE/README và `build.yaml`; chưa chạy daemon/provider hoặc kiểm tương đương SDK |
| Cơ chế đã đọc | `fractional.go` phân biệt explicit hashing input với nhánh implicit; nhánh implicit dùng `[flagKey, targetingKey]`, từ chối missing/null/non-string/empty `targetingKey`. Do đó không ghi "mọi rollout đều bắt buộc targetingKey": input explicit là đường khác. |
| CI | `build.yaml` chạy `make test` và có lane FIPS; không suy nhãn FIPS trong workflow thành chứng nhận hệ triển khai hoặc mọi bản phân phối. |
| Tích hợp | Ghim daemon/provider/schema/flag version và context; lập fixture assignment cho cùng subject qua client/server, login, restart, đổi rule. Định nghĩa fallback khi mất nguồn hoặc lỗi evaluation; ghi reason/error cùng exposure, không chỉ giá trị boolean. |
| Giới hạn | Percentage rollout không tự là randomization đúng ở cấp account/team; thay key hoặc rule có thể đổi tập nhận. Cần phân tích thống kê và pipeline exposure riêng. Không dùng feature flag làm cổng quyền truy cập dữ liệu. |

**Hợp đồng từ khám phá đến phát hành:**

1. Chọn một tác vụ khách hàng và quyết định cụ thể: tỷ lệ hoàn thành được chấp nhận, thời gian/chi phí tới đầu ra, defect escape/rework; giữ cả phân khúc và guardrail. Với xưởng nội bộ, số dòng code/PR/agent chạy là activity, không tự là giá trị.
2. Trước xây lớn, phỏng vấn/quan sát hoặc prototype theo §1–§3; đối chiếu lựa chọn nhỏ, quy trình thủ công và baseline hiện có. Nếu traffic thấp hoặc đơn vị là cả khách hàng, ưu tiên usability/cohort có giới hạn thay vì A/B thiếu lực.
3. Đóng băng metric contract: numerator/denominator, window, assignment unit, consent, exposure, query/version, exclusion và phương pháp dừng. Chi phí/tác vụ đạt cần tính cả sửa tay/review/retry, không chỉ tiền token của lần gọi thành công.
4. Trước rollout, chạy fixture event, A/A và SRM theo phương pháp đã chọn; kiểm dữ liệu trùng/thiếu, context thay sau login, cross-tenant leakage và fallback. Một evaluation thành công nhưng chưa có exposure hợp lệ không được tính vào mẫu đã thấy treatment.
5. Phát hành theo flag với owner/expiry, guardrail latency/crash/chi phí và kill switch diễn tập; kết nối [32](../32-platform-delivery-engineering/README.md) và [33](../33-reliability-observability-operations/README.md). Hết thời hạn phải có quyết định giữ/bỏ/đo thêm và dọn flag theo quy trình.
6. Báo effect size/khoảng bất định theo phân khúc, tác động guardrail, mẫu bị loại và chi phí trên đầu ra được chấp nhận. Không kết luận "không khác" khi phép thử thiếu lực; không dùng traffic bên trong xưởng thay người dùng đích.

**Đã đổi so với đợt trước:** bổ sung lớp provider/daemon và kiểm assignment, tách nó khỏi exposure/experiment engine; đưa outcome economics vào nghiệm thu phần mềm. **Nguồn §5:** [README.md](https://github.com/open-feature/flagd/blob/902555686f8bb1a89fe40c4b532e78c4e098110d/README.md) · [LICENSE](https://github.com/open-feature/flagd/blob/902555686f8bb1a89fe40c4b532e78c4e098110d/LICENSE) · [core/pkg/evaluator/fractional.go](https://github.com/open-feature/flagd/blob/902555686f8bb1a89fe40c4b532e78c4e098110d/core/pkg/evaluator/fractional.go) · [core/pkg/evaluator/json.go](https://github.com/open-feature/flagd/blob/902555686f8bb1a89fe40c4b532e78c4e098110d/core/pkg/evaluator/json.go) · [.github/workflows/build.yaml](https://github.com/open-feature/flagd/blob/902555686f8bb1a89fe40c4b532e78c4e098110d/.github/workflows/build.yaml); phương pháp nghiên cứu/SRM tiếp tục dùng nguồn gốc đã dẫn ở §3.

<a id="anhkysuai-2026-11-23"></a>

## Đánh giá từ kho Anh Kỹ Sư AI — 23/11/2026

Phần này có **4 hồ sơ hoặc phạm vi đối chiếu** từ [nguồn tuyển chọn](https://anhkysuai.com/kho/). [Bảng đủ 1.295 repo](../data/collections/anhkysuai-kho.json) ghi trạng thái đối chiếu từng link; [danh sách URL](../data/collections/anhkysuai-kho-links.txt) phục vụ tra cứu. Nguồn tuyển chọn giúp phát hiện repo; đánh giá bên dưới dựa trên clone và permalink upstream cùng metadata GitHub ngày 2026-11-23.

Mức `docs-read`/`code-read` chỉ áp dụng phạm vi ghi tại mỗi hồ sơ. Chưa cài, build, chạy test hay benchmark mã upstream. Giấy phép có thể tách theo code, model, nội dung, asset hoặc bản enterprise; con số/tuyên bố của tác giả chưa được tái lập nếu không có ghi chú khác.

<a id="anhkysuai-2026-11-23-umami"></a>

### Umami

**Repo:** [umami-software/umami](https://github.com/umami-software/umami) · **License:** MIT · **★ 40,308 (GitHub API, 2026-11-23)**

**Mục đích:** Nền tảng web/product analytics có thể tự host.

**Giá trị và cơ chế:** Tài liệu cài đặt dùng Node.js, PostgreSQL và APP_SECRET; build tạo schema và tài khoản ban đầu, phù hợp tham khảo kiến trúc analytics nằm trong hạ tầng sản phẩm.

**Giới hạn:** Chưa kiểm payload tracker, recorder hoặc chính sách lưu dữ liệu. README yêu cầu đổi mật khẩu tài khoản ban đầu; CI đặt SKIP_DB_CHECK nên build pass không tự chứng minh kết nối dữ liệu thực tế.

**Cách tham khảo/tích hợp:** Thiết lập secret riêng, giới hạn quyền DB và xác định rõ sự kiện nào được thu thập trước khi gắn tracker.

**Thay thế:** plausible, [PostHog](../28-product-discovery-experimentation/README.md#posthog), matomo.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`aad2c4cedd5c`](https://github.com/umami-software/umami/commit/aad2c4cedd5c0b3bc4d361843830a0bb47cf79c4). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/umami-software/umami/blob/aad2c4cedd5c0b3bc4d361843830a0bb47cf79c4/README.md) · [LICENSE](https://github.com/umami-software/umami/blob/aad2c4cedd5c0b3bc4d361843830a0bb47cf79c4/LICENSE) · [metadata GitHub](https://api.github.com/repos/umami-software/umami).

<a id="anhkysuai-2026-11-23-plausible-analytics"></a>

### Plausible Analytics

**Repo:** [plausible/analytics](https://github.com/plausible/analytics) · **License:** AGPL-3.0 · **★ 29,915 (GitHub API, 2026-11-23)**

**Mục đích:** Phân tích truy cập website với dashboard và bản Community tự lưu trữ.

**Giá trị và cơ chế:** README nhấn mạnh tracker tối giản, sự kiện và báo cáo dễ vận hành; đáng tham khảo thiết kế analytics tập trung chỉ số thiết yếu.

**Giới hạn:** Mô tả không cookie và tuân thủ riêng tư là tuyên bố upstream, chưa kiểm tra lưu lượng hay cơ sở pháp lý. Cloud và Community có phạm vi tính năng riêng; cần vận hành kho dữ liệu.

**Cách tham khảo/tích hợp:** Xác định sự kiện cần đo, kiểm dữ liệu thực gửi đi và lưu lượng trước thay hệ analytics hiện có.

**Thay thế:** [Umami](../28-product-discovery-experimentation/README.md#anhkysuai-2026-11-23-umami), [PostHog](../28-product-discovery-experimentation/README.md#posthog), matomo.

**Bằng chứng:** `docs-read`, ngày 2026-11-23, commit [`418da46de5e0`](https://github.com/plausible/analytics/commit/418da46de5e09c6b1113772d1f15d375527130b3). README và các tài liệu/manifest/CI hiện diện, đọc chọn lọc; chưa kiểm implementation. Chưa cài/chạy upstream.

**Nguồn:** [README.md](https://github.com/plausible/analytics/blob/418da46de5e09c6b1113772d1f15d375527130b3/README.md) · [LICENSE.md](https://github.com/plausible/analytics/blob/418da46de5e09c6b1113772d1f15d375527130b3/LICENSE.md) · [metadata GitHub](https://api.github.com/repos/plausible/analytics).

<a id="anhkysuai-makeplane-plane"></a>

### Plane

**Repo:** [makeplane/plane](https://github.com/makeplane/plane) · **License:** AGPL-3.0-only · **Kiểm:** 2026-11-23, `docs-read`, [`57a876da1d83`](https://github.com/makeplane/plane/tree/57a876da1d83ce3309543464325a44e90b2f5c96) (commit 2026-11-23). **Sao:** 63,008 tại 2026-11-23 theo [GitHub API](https://api.github.com/repos/makeplane/plane).

| Mục | Đánh giá |
|---|---|
| Mục đích | Công cụ quản lý công việc, chu kỳ phát triển, module, trang ghi chú và lộ trình sản phẩm. |
| Giá trị và cơ chế theo tài liệu | README trình bày cách nối work item, cycles và views; monorepo có cổng lint/typecheck và workflow build Community Edition. |
| Giới hạn | Tính năng phân tích và AI trong trang là tuyên bố tài liệu, chưa chạy kiểm. Tự host còn cần quản lý dữ liệu, tệp tải lên và nâng cấp; AGPL áp dụng cho mã trong phạm vi đã đọc. |
| Điều kiện tích hợp | Dùng môi trường thử theo Docker hoặc Kubernetes được tài liệu chỉ dẫn; kiểm migration, phân quyền và xuất dữ liệu trước khi đưa công việc thật vào. |
| Lựa chọn đối chiếu | OpenProject; Taiga; Huly. |

**Phạm vi bằng chứng:** đã clone, đọc trích đoạn tài liệu, giấy phép và các file cấu hình được dẫn dưới đây; chưa chạy mã, build, benchmark hoặc test upstream. `docs-read` không phải kiểm chứng implementation.

**Nguồn tại cùng SHA:** [README.md](https://github.com/makeplane/plane/blob/57a876da1d83ce3309543464325a44e90b2f5c96/README.md) · [COPYRIGHT.txt](https://github.com/makeplane/plane/blob/57a876da1d83ce3309543464325a44e90b2f5c96/COPYRIGHT.txt) · [COPYRIGHT_CHECK.md](https://github.com/makeplane/plane/blob/57a876da1d83ce3309543464325a44e90b2f5c96/COPYRIGHT_CHECK.md) · [LICENSE.txt](https://github.com/makeplane/plane/blob/57a876da1d83ce3309543464325a44e90b2f5c96/LICENSE.txt) · [package.json](https://github.com/makeplane/plane/blob/57a876da1d83ce3309543464325a44e90b2f5c96/package.json) · [.github/workflows/build-branch.yml](https://github.com/makeplane/plane/blob/57a876da1d83ce3309543464325a44e90b2f5c96/.github/workflows/build-branch.yml).

<a id="anhkysuai-dubinc-dub.link"></a>

### Dub Links

**Repo:** [dubinc/dub.link](https://github.com/dubinc/dub.link) · **License:** AGPL-3.0; thư mục ee theo giấy phép riêng · **Kiểm:** 2026-11-23, `docs-read`, [`6b463b4bdd9e`](https://github.com/dubinc/dub.link/tree/6b463b4bdd9ed2fd9aa416f67b5b77d317b1471e) (commit 2026-10-26). **Sao:** 25,217 tại 2026-11-23 theo [GitHub API](https://api.github.com/repos/dubinc/dub.link).

| Mục | Đánh giá |
|---|---|
| Mục đích | Nền tảng link ngắn, attribution và theo dõi chuyển đổi. |
| Giá trị và cơ chế theo tài liệu | README liệt kê Next.js/Prisma, Redis/analytics/database và nhiều dịch vụ ngoài; CI có public API tests, hữu ích để xem cấu trúc tích hợp tăng trưởng sản phẩm. |
| Giới hạn | LICENSE tách hai nhánh thư mục ee; không gắn AGPL cho toàn monorepo. Số click trong mô tả không được đo lại; self-host còn phụ thuộc cấu hình dịch vụ/credentials. |
| Điều kiện tích hợp | Thử domain/link và event conversion trên dữ liệu giả, kiểm privacy/retention và chống lạm dụng redirect; đối chiếu CE/EE và chi phí backend trước triển khai. |
| Lựa chọn đối chiếu | Shlink; YOURLS; Kutt. |

**Phạm vi bằng chứng:** đã clone, đọc trích đoạn tài liệu, giấy phép và các file cấu hình được dẫn dưới đây; chưa chạy mã, build, benchmark hoặc test upstream. `docs-read` không phải kiểm chứng implementation.

**Nguồn tại cùng SHA:** [README.md](https://github.com/dubinc/dub.link/blob/6b463b4bdd9ed2fd9aa416f67b5b77d317b1471e/README.md) · [LICENSE.md](https://github.com/dubinc/dub.link/blob/6b463b4bdd9ed2fd9aa416f67b5b77d317b1471e/LICENSE.md) · [package.json](https://github.com/dubinc/dub.link/blob/6b463b4bdd9ed2fd9aa416f67b5b77d317b1471e/package.json) · [.github/workflows/e2e.yaml](https://github.com/dubinc/dub.link/blob/6b463b4bdd9ed2fd9aa416f67b5b77d317b1471e/.github/workflows/e2e.yaml).

## Nguồn

Các permalink trong từng hồ sơ cố định đúng phiên bản đã đọc; số sao/trạng thái archive là snapshot GitHub API ngày 2026-11-02. Không chạy mã, huấn luyện model hoặc tái lập kết quả của upstream.

<a id="nt-2026-11-23"></a>

## Nâng trần theo khoảng trống — 23/11/2026

Phần này có các hồ sơ mới của đợt nâng trần: mười trinh sát tìm trên internet và GitHub những mảng mà chuyên mục còn thiếu hoặc chỉ có hồ sơ cũ, rồi mỗi repo được clone nông tại một commit cố định, đọc LICENSE, README, ít nhất một file triển khai thật và CI nếu có; không cài hay chạy mã upstream. Mô tả của trinh sát nhiều chỗ sai so với mã thật, và các chỗ đó được sửa ngay trong từng hồ sơ. Số sao lấy sau bằng GitHub search API nên có thể để trống.

<a id="nt-go-feature-flag"></a>

### GO Feature Flag

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/thomaspoignant/go-feature-flag |
| License | MIT |
| Phiên bản đã đọc | `df297b611c6e816a8f4ae88d4c2eb100bd8f728a` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-23; code-read; đã đọc LICENSE, README.md, modules/core/utils/hash.go, modules/core/flag/internal_flag.go, modules/core/flag/rule.go; chưa chạy upstream |
| Khoảng trống lấp | Feature flag an toàn: chuẩn OpenFeature và cấu hình theo ngữ cảnh |
| Cơ chế đáng học | - `modules/core/utils/hash.go`: `BuildHash` = FNV-1a(tên cờ + bucketing key) chia dư theo `maxPercentage`, nên cùng người dùng luôn rơi vào cùng nhóm và không cấp phát chuỗi.<br>- `modules/core/flag/internal_flag.go`: `selectVariation` duyệt các rule theo thứ tự, rule đầu khớp thắng, sau đó đến default rule; lỗi `errRuleNotApply` thì sang rule kế; kết quả có cờ `cacheable`.<br>- `rule.go`: progressive rollout và percentage dùng cùng hàm băm; `BucketingKey` tùy chỉnh được.<br>- Retriever, exporter và notifier là các gói thay thế được (`retriever/`, `exporter/`, `notifier/`). |
| Tiêu chí và cách kiểm | CI `ci.yml` chạy build, lint, `make test`, coverage, benchmark, kiểm swagger sinh lại, `make vuln-check-relayproxy`, build WASM và `make provider-tests` (dựng 2 relay proxy rồi chạy test tích hợp provider các ngôn ngữ). Có fuzz test cho `InternalFlag`. Kiểm bằng máy; chưa chạy. |
| Giới hạn và rủi ro | MIT (LICENSE; examples/demo cũng MIT). Dữ liệu rời máy chỉ khi cấu hình exporter/notifier (S3, Kafka, webhook, Slack); bật xuất dữ liệu đánh giá cần cân nhắc dữ liệu người dùng trong evaluation context. Relay proxy mặc định cần cấu hình API key để không mở. Một maintainer chính (chưa xác minh số liệu đóng góp). |
| So với | Unleash (server có UI, mục 28), flagd (provider OpenFeature gọn), OpenFeature spec (chuẩn, hồ sơ đợt này) |
| Nguồn | [LICENSE](https://github.com/thomaspoignant/go-feature-flag/blob/df297b611c6e816a8f4ae88d4c2eb100bd8f728a/LICENSE) · [README.md](https://github.com/thomaspoignant/go-feature-flag/blob/df297b611c6e816a8f4ae88d4c2eb100bd8f728a/README.md) · [hash.go](https://github.com/thomaspoignant/go-feature-flag/blob/df297b611c6e816a8f4ae88d4c2eb100bd8f728a/modules/core/utils/hash.go) · [internal_flag.go](https://github.com/thomaspoignant/go-feature-flag/blob/df297b611c6e816a8f4ae88d4c2eb100bd8f728a/modules/core/flag/internal_flag.go) · [rule.go](https://github.com/thomaspoignant/go-feature-flag/blob/df297b611c6e816a8f4ae88d4c2eb100bd8f728a/modules/core/flag/rule.go) · [integration_tests.sh](https://github.com/thomaspoignant/go-feature-flag/blob/df297b611c6e816a8f4ae88d4c2eb100bd8f728a/openfeature/provider_tests/integration_tests.sh) · [ci.yml](https://github.com/thomaspoignant/go-feature-flag/blob/df297b611c6e816a8f4ae88d4c2eb100bd8f728a/.github/workflows/ci.yml) |

<a id="nt-openfeature-spec"></a>

### OpenFeature Specification

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/open-feature/spec |
| License | Apache-2.0 |
| Phiên bản đã đọc | `b489ba9134ee081cecaf18a28b544ddabc1b25f7` (commit 2026-11-15) |
| Kiểm chứng | 2026-11-23; docs-read; đã đọc LICENSE, README.md, version.txt, specification/sections/02-providers.md, specification/assets/provider-tck/README.md; chưa chạy upstream |
| Khoảng trống lấp | Feature flag an toàn: chuẩn OpenFeature và cấu hình theo ngữ cảnh |
| Cơ chế đáng học | - Yêu cầu đánh số (ví dụ 2.1.1) trong `specification/sections/01..06-*.md`; `tools/specification_parser` sinh `specification.json` và CI kiểm JSON được sinh lại cùng lint từ khóa RFC 2119 (`pr-checks.yaml`).<br>- `specification/assets/provider-tck/`: 6 file gherkin (evaluation, errors, events, lifecycle, metadata, reason), `flags/canonical-flags.json`, `openapi/control-api.yaml` phải đi cùng nhau; flag mẫu thiết kế để bắt lỗi (giá trị falsy, `missing-flag` phải vắng, số nguyên 2^53-1).<br>- Cơ chế khả năng: thẻ như `@events`, `@stale`, `@targeting`; provider khai báo thẻ hỗ trợ, scenario chưa khai báo bị báo skipped kèm lý do, không bao giờ pass.<br>- Mô-đun Go `provider-tck` chỉ nhúng các artifact bằng `embed.FS`. |
| Tiêu chí và cách kiểm | Kiểm bằng máy ở hai tầng: spec (parser + lint + ToC trong CI) và provider (gherkin chạy bằng suite ở repo khác, ví dụ test provider của go-feature-flag). Repo này tự nó không có runner TCK, nên không tự kiểm provider nào. Chưa chạy. |
| Giới hạn và rủi ro | Apache-2.0. Đây là đặc tả, không phải triển khai: SDK không tự đánh giá cờ (README). TCK ghi rõ là thử nghiệm, tập scenario là tập con đại diện, từ vựng có thể đổi, và việc không khai báo một thẻ không phải vi phạm đặc tả. Mô tả trinh sát đúng về 0.1.0 ngày 2026-10-16 nhưng làm TCK nghe như đã hoàn chỉnh. |
| So với | flagd (triển khai tham chiếu, mục 28), Unleash, GO Feature Flag (provider OpenFeature, hồ sơ đợt này) |
| Nguồn | [LICENSE](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/LICENSE) · [README.md](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/README.md) · [version.txt](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/version.txt) · [02-providers.md](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/specification/sections/02-providers.md) · [README.md](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/specification/assets/provider-tck/README.md) · [evaluation.feature](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/specification/assets/provider-tck/gherkin/evaluation.feature) · [CHANGELOG.md](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/specification/assets/provider-tck/CHANGELOG.md) · [pr-checks.yaml](https://github.com/open-feature/spec/blob/b489ba9134ee081cecaf18a28b544ddabc1b25f7/.github/workflows/pr-checks.yaml) |

<a id="n2-2026-11-24"></a>

## Nâng trần đợt hai — 23/11/2026

Hồ sơ lập trong đợt nâng trần thứ hai: đọc mã hoặc tài liệu tại commit cố định, chưa chạy upstream; mô tả của trinh sát sai ở nhiều repo nên điều ghi ở đây là điều đã đọc.

<a id="n2-superposition"></a>

### Superposition

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/juspay/superposition |
| License | Apache-2.0 |
| Phiên bản đã đọc | `cbde69e1fe49832387a3f98364b9f4cb85fee031` (commit 2026-11-23) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, config.rs, experiment.rs, validation_functions.rs, ci_check_pr.yaml, makefile; chưa chạy upstream |
| Khoảng trống lấp | Feature flag an toàn: chuẩn OpenFeature và cấu hình theo ngữ cảnh |
| Cơ chế đáng học | - `superposition_core/src/config.rs`: `eval_config` lọc theo prefix, tính cohort cục bộ, áp overrides lên default với `MergeStrategy`; mô hình dimension, context, override.<br>- `experiment.rs`: chọn variant theo `traffic_percentage` và `calculate_bucket_index(identifier, group_id)` băm ra 0-99; nhóm thử nghiệm có điều kiện context.<br>- `context_aware_config/src/validation_functions.rs`: chạy hàm kiểm định do người dùng viết trong runtime JS (`rustyscript`) với `console` bị thay để gom log; crate `superposition_provider` cài `FeatureProvider` của OpenFeature (`local_provider.rs`, chỉ thấy qua grep). |
| Tiêu chí và cách kiểm | CI (`ci_check_pr.yaml`) có job format và lint (`make check`: fmt, leptosfmt, clippy `-Dwarnings`), kiểm conventional commit, test (`make test` gồm `cargo test` và khởi chạy dịch vụ), build Java, test provider đa ngôn ngữ. Kiểm bằng máy nhưng test cần Postgres và nhiều toolchain (Bun, JDK, Haskell). Tuyên bố an toàn (staggered rollout, revert) của README: chưa xác minh từng cái. |
| Giới hạn và rủi ro | Apache-2.0. Nhấn mạnh feature flag chỉ là phụ; thực chất là cấu hình có phiên bản. `std DefaultHasher` không bảo đảm ổn định giữa các bản Rust (theo tài liệu thư viện chuẩn), nên bucket có thể đổi khi nâng toolchain nếu mỗi client tự build khác nhau: nên kiểm chéo ngôn ngữ (chưa xác minh). Có crate quan sát (observability) nhưng chưa đọc telemetry rời máy. Dự án hoạt động, commit 2026-11-23. |
| So với | OpenFeature spec, flagd, Unleash, GrowthBook (thí nghiệm). |
| Nguồn | [README.md](https://github.com/juspay/superposition/blob/cbde69e1fe49832387a3f98364b9f4cb85fee031/README.md) · [LICENSE](https://github.com/juspay/superposition/blob/cbde69e1fe49832387a3f98364b9f4cb85fee031/LICENSE) · [config.rs](https://github.com/juspay/superposition/blob/cbde69e1fe49832387a3f98364b9f4cb85fee031/crates/superposition_core/src/config.rs) · [experiment.rs](https://github.com/juspay/superposition/blob/cbde69e1fe49832387a3f98364b9f4cb85fee031/crates/superposition_core/src/experiment.rs) · [validation_functions.rs](https://github.com/juspay/superposition/blob/cbde69e1fe49832387a3f98364b9f4cb85fee031/crates/context_aware_config/src/validation_functions.rs) · [ci_check_pr.yaml](https://github.com/juspay/superposition/blob/cbde69e1fe49832387a3f98364b9f4cb85fee031/.github/workflows/ci_check_pr.yaml) · [makefile](https://github.com/juspay/superposition/blob/cbde69e1fe49832387a3f98364b9f4cb85fee031/makefile) |

<a id="n2-confseq"></a>

### ConfSeq

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/gostevehoward/confseq |
| License | MIT |
| Phiên bản đã đọc | `c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67` (commit 2026-11-22) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE, pyproject.toml, check-python-package.yml, betting.py, uniform_boundaries.h, test_boundaries.py; chưa chạy upstream |
| Khoảng trống lấp | Thí nghiệm A/B: thống kê tuần tự (chỉ phần này; không có SRM, CUPED) |
| Cơ chế đáng học | - `src/confseq/uniform_boundaries.h`: thư viện header-only C++ cài các biên mixture (normal, gamma-exponential, gamma-Poisson, beta-binomial) và polynomial stitching; `boundaries.cpp` là lớp pybind11.<br>- `src/confseq/betting.py`: martingale cược (`betting_mart`, `betting_cs`, `hedged_cs`, `dKelly_cs`) cho trung bình biến bị chặn, có nhánh lấy mẫu không hoàn lại (tham số N).<br>- `test_boundaries.py` ghim giá trị số tham chiếu và việc từ chối `s` âm. |
| Tiêu chí và cách kiểm | CI chạy flake8, test C++ (googletest, `make -C test runtests`) và `pytest -m "not random"` trên Python 3.10-3.14, Ubuntu và macOS. Test ngẫu nhiên gắn nhãn `random` bị loại khỏi CI. Kiểm bằng máy, nhưng độ phủ thống kê thực tế (tỷ lệ phủ nominal) chưa được tự chạy. |
| Giới hạn và rủi ro | MIT. README tự nói `early-stage development` và không ổn định; số bản 0.0.11. Cần Boost headers để build. Không có tích hợp nền tảng thí nghiệm, SRM, CUPED hay cảnh báo; chỉ là khối thống kê tuần tự nên cần tự ghép vào pipeline. Giao diện R chỉ phủ một phần. |
| So với | GrowthBook, Statsig/Eppo (nếu có hồ sơ); xem PostHog trong chuyên mục 28. |
| Nguồn | [README.md](https://github.com/gostevehoward/confseq/blob/c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67/README.md) · [LICENSE](https://github.com/gostevehoward/confseq/blob/c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67/LICENSE) · [pyproject.toml](https://github.com/gostevehoward/confseq/blob/c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67/pyproject.toml) · [check-python-package.yml](https://github.com/gostevehoward/confseq/blob/c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67/.github/workflows/check-python-package.yml) · [betting.py](https://github.com/gostevehoward/confseq/blob/c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67/src/confseq/betting.py) · [uniform_boundaries.h](https://github.com/gostevehoward/confseq/blob/c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67/src/confseq/uniform_boundaries.h) · [test_boundaries.py](https://github.com/gostevehoward/confseq/blob/c08c6a66f77fbb2797c4d54e8b226fe8c42a5b67/test/python_tests/test_boundaries.py) |

<a id="n2-openpanel"></a>

### OpenPanel

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/openpanel-dev/openpanel |
| License | AGPL-3.0 |
| Phiên bản đã đọc | `a5a6eb7d62c9579620ec5e3fbfd4ce760f3d8073` (commit 2026-11-06) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README.md, LICENSE.md, packages/core/src/modules/ai/src/self-tracking.ts, packages/core/src/buffers/event-buffer.ts, docs/SCALING.md, .github/workflows/docker-build.yml; chưa chạy upstream |
| Khoảng trống lấp | Theo dõi sự kiện và product analytics tự host (event, funnel, cohort, session replay); không phải CDP hay tracking plan |
| Cơ chế đáng học | - Đường ghi sự kiện qua bộ đệm: `packages/core/src/buffers/event-buffer.ts` (trích `project_id` không cần parse JSON đầy đủ, publish sự kiện qua Redis), cùng session-buffer, profile-buffer, replay-buffer; có test failover ClickHouse (`clickhouse-failover.test.ts`).<br>- Tự quan sát lời gọi LLM: `packages/core/src/modules/ai/src/self-tracking.ts` bọc model bằng middleware của chính SDK, chỉ bật khi cấu hình `OP_CLIENT_ID`, nếu không trả model nguyên bản.<br>- Tài liệu quy mô `docs/SCALING.md`: bảng sự kiện/giây trên một máy đo ngày 2026-09-12, nói rõ không ngoại suy.<br>- SDK web trong `packages/sdks/web` (tracker.ts và test), cookieless theo README (chưa xác minh). |
| Tiêu chí và cách kiểm | Workflow `.github/workflows/docker-build.yml` dựng ảnh Docker và smoke test khi push (đã mở); nhiều file `*.test.ts` trong packages/core. Số đo hiệu năng trong SCALING.md là tự báo, chưa chạy lại. |
| Giới hạn và rủi ro | AGPL-3.0: dịch vụ mạng sửa đổi phải công bố mã. TRADEMARK.md hạn chế dùng tên và logo. Tự host cần ClickHouse và Redis. Tuyên bố ``GDPR-compliant`` và ``cookieless`` là tự báo. Không đọc phần billing/payments. Thư mục `justfuckinguseopenpanel` và file `bklit-issues.md` là nội dung phụ trong repo. |
| So với | posthog, plausible-analytics, umami, growthbook |
| Nguồn | [README.md](https://github.com/openpanel-dev/openpanel/blob/a5a6eb7d62c9579620ec5e3fbfd4ce760f3d8073/README.md) · [LICENSE.md](https://github.com/openpanel-dev/openpanel/blob/a5a6eb7d62c9579620ec5e3fbfd4ce760f3d8073/LICENSE.md) · [self-tracking.ts](https://github.com/openpanel-dev/openpanel/blob/a5a6eb7d62c9579620ec5e3fbfd4ce760f3d8073/packages/core/src/modules/ai/src/self-tracking.ts) · [event-buffer.ts](https://github.com/openpanel-dev/openpanel/blob/a5a6eb7d62c9579620ec5e3fbfd4ce760f3d8073/packages/core/src/buffers/event-buffer.ts) · [SCALING.md](https://github.com/openpanel-dev/openpanel/blob/a5a6eb7d62c9579620ec5e3fbfd4ce760f3d8073/docs/SCALING.md) · [docker-build.yml](https://github.com/openpanel-dev/openpanel/blob/a5a6eb7d62c9579620ec5e3fbfd4ce760f3d8073/.github/workflows/docker-build.yml) |

<a id="n2-flipt-v2"></a>

### Flipt v2

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/flipt-io/flipt |
| License | FCL-1.0-MIT (Fair Core License, chuyển sang MIT sau 2 năm; chưa phải OSI); `errors/`, `rpc/flipt`, `sdk/go` có LICENSE MIT riêng; `internal/coss/` mang header giấy phép trả phí |
| Phiên bản đã đọc | `e98febd579aeeced549ae812fccd0064ac8811d7` (commit 2026-11-21) |
| Kiểm chứng | 2026-11-24; code-read; đã đọc README, LICENSE, errors/LICENSE, internal/coss/signing/gpg.go, internal/coss/license/license.go, internal/telemetry/telemetry.go, cmd/flipt/main.go, internal/storage/git/repository.go, test.yml, integration-test.yml; chưa chạy upstream |
| Khoảng trống lấp | Feature flag GitOps và quản trị vòng đời flag |
| Cơ chế đáng học | - Cờ và namespace nằm trong kho Git của chính chủ; `internal/storage/git/repository.go` bọc go-git với `UpdateAndPush` tạo commit từ thay đổi ghi vào filesystem ảo, có `UpdateIfHeadMatches` để từ chối ghi khi HEAD đã đổi (trả lỗi xung đột thay vì chạy lại).<br>- Mỗi môi trường ánh xạ tới nhánh, thư mục hoặc kho riêng (theo README); thay đổi cờ đi qua nhánh và diff như mã.<br>- Lõi nằm trong `internal/`; phần trả phí tách riêng ở `internal/coss/` (ký commit GPG, webhook, secrets Vault/AWS/GCP/Azure), kiểm khoá bằng Keygen trong `internal/coss/license/license.go`.<br>- Snapshot đọc cờ từ cây Git (`internal/storage/fs/snapshot.go` theo tên hàm; chưa đọc thân) và có schema cấu hình `config/flipt.schema.json`. |
| Tiêu chí và cách kiểm | CI `test.yml` chạy unit test Go qua Dagger kèm Codecov (`fail_ci_if_error: true`) và job riêng cho macOS; `integration-test.yml` chạy kiểm tích hợp. Có `config/schema_test.go` kiểm schema cấu hình. Đã mở hai workflow; chưa chạy. Kiểm bằng máy, không có ngưỡng độ phủ ghi trong workflow đã đọc. |
| Giới hạn và rủi ro | License lõi là Fair Core License (FCL-1.0-MIT): không phải OSI ngay, cấm Competing Use (bán sản phẩm/dịch vụ thay thế hoặc cùng chức năng), chuyển sang MIT sau 2 năm theo điều khoản FCL. Chỉ `errors/`, `rpc/flipt`, `sdk/go` có LICENSE MIT riêng. File trong `internal/coss/` mang header nói không được dùng nếu không có giấy phép trả phí (chặt hơn phần Limitations của FCL, chỉ cấm vượt khoá). Usage ping (UUID, phiên bản, OS, kiến trúc) qua Segment bật mặc định (`TelemetryEnabled: true`), tắt khi có `DO_NOT_TRACK`, `CI` hoặc bản không phải release. Nhánh mặc định là `v2`, bản v1 ở `main`. Tuyên bố 'zero dependencies' và SSE là của README (chưa xác minh). |
| So với | Unleash (`unleash`) và flagd (`flagd`) cùng nhóm feature flag; GO Feature Flag (`go-feature-flag`) cũng đọc cờ từ file/Git; chuẩn client là OpenFeature (`openfeature-spec`). Flipt khác ở chỗ ghi ngược về Git có kiểm HEAD. |
| Nguồn | [README](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/README.md) · [LICENSE](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/LICENSE) · [errors/LICENSE](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/errors/LICENSE) · [gpg.go](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/internal/coss/signing/gpg.go) · [license.go](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/internal/coss/license/license.go) · [telemetry.go](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/internal/telemetry/telemetry.go) · [main.go](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/cmd/flipt/main.go) · [repository.go](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/internal/storage/git/repository.go) · [test.yml](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/.github/workflows/test.yml) · [integration-test.yml](https://github.com/flipt-io/flipt/blob/e98febd579aeeced549ae812fccd0064ac8811d7/.github/workflows/integration-test.yml) |

<a id="seo-2026-11-29"></a>

## Cụm SEO hiện đại: SEO · AEO · GEO · AIO · SXO (infographic người dùng gửi, đọc mã 29/11/2026)

Infographic "Modern SEO Cluster" chia việc tối ưu tìm kiếm thành năm trụ: **SEO** (kỹ thuật, on-page, thẩm quyền chủ đề, thực thể và ngữ nghĩa, off-page), **AEO** (đoạn trích nổi bật, nội dung theo câu hỏi, tìm kiếm giọng nói, FAQ, AI Overview), **GEO** (trích dẫn AI, độ hiển thị trên LLM, lượt nhắc thương hiệu, tín hiệu thực thể, đề xuất từ AI), **AIO** (độ hiển thị trên tìm kiếm AI, tối ưu nội dung cho AI, AI Overview, AI Mode, phân tích tìm kiếm AI) và **SXO** (ý định tìm kiếm, UX và trải nghiệm trang, CRO, trải nghiệm nội dung, tương tác và giữ chân). Phần này đối chiếu sơ đồ với nguồn gốc, gắn mỗi trụ với chuẩn, cổng kiểm và công cụ đã có trong kho, rồi thêm tám hồ sơ cho chỗ còn trống. Mỗi repo mới được clone nông tại commit ghi trong hồ sơ, đọc LICENSE, README và file triển khai chính; không cài hay chạy mã upstream.

### Đọc sơ đồ cho đúng

- **AEO, GEO và AIO chồng lấn rất nhiều.** Cả ba đều nói về một việc: được hệ thống AI trả lời nhắc tới hoặc trích dẫn. "AI Overview" còn xuất hiện ở cả AEO lẫn AIO. Đây là cách đặt tên của giới marketing, không phải ba ngành tách biệt; trong kho, chúng được xếp chung một lớp đo là **độ hiển thị trên AI** (mention, citation, share of voice).
- **Google nói không có yêu cầu riêng.** Trang Search Central "AI features and your website" ghi rằng để xuất hiện trong AI Overviews hay AI Mode, trang chỉ cần được index và đủ điều kiện hiện snippet; không có yêu cầu kỹ thuật nào thêm. Lưu lượng từ tính năng AI được tính chung trong báo cáo Search Console. Điều khiển vẫn là `nosnippet`, `data-nosnippet`, `max-snippet` và `noindex`. Nghĩa là trụ SEO vẫn là nền của AEO/GEO/AIO, không bị thay thế.
- **GEO có nghiên cứu gốc, nhưng con số không chuyển thẳng sang thực tế.** Bài GEO (Aggarwal và cộng sự, arXiv 2311.09735, KDD 2024) báo các chỉnh sửa như thêm trích dẫn, số liệu, nguồn đáng tin tăng độ hiển thị tới 40% **trên benchmark GEO-bench với engine mô phỏng** dùng `gpt-3.5-turbo-16k`. AutoGEO (ICLR 2026) nhấn mạnh quy tắc rút ra phải chạy lại cho từng engine và từng lĩnh vực. Các con số trên README sản phẩm (ví dụ "+527% lưu lượng AI", "đoạn 134–167 từ được trích nhiều nhất") không có nguồn đi kèm: coi là **(chưa xác minh)**.
- **Một số kỹ thuật "tối ưu cho AI" chạm chính sách spam.** Google định nghĩa *cloaking* là đưa nội dung khác nhau cho người dùng và công cụ tìm kiếm để thao túng xếp hạng, và từ 3/2024 có chính sách *scaled content abuse*: tạo hàng loạt trang chủ yếu để thao túng xếp hạng là spam, dù viết bằng người, tự động hay AI tạo sinh. Phục vụ bản riêng theo User-Agent của bot và sản xuất bài hàng loạt để "phủ" AI cần được kiểm theo hai chính sách này trước khi dùng.

### Bản đồ năm trụ → chuẩn, cổng kiểm, công cụ

| Trụ | Chuẩn / nguồn gốc | Cổng kiểm bằng máy | Công cụ (hồ sơ trong kho) |
|---|---|---|---|
| SEO | Google Search Essentials, chính sách spam; robots.txt (RFC 9309); [schema.org](../24-ai-data-engineering/README.md#6c-business-ontology-cho-doanh-nghiệp-quy-trình-8-bước-core-mở-rộng-theo-ngành-kiến-trúc-5-lớp-và-công-cụ-mở-cho-từng-bước-3-infographic-người-dùng-gửi-8112026) | [Lighthouse](../30-software-testing-quality/README.md#anhkysuai-googlechrome-lighthouse), [Lighthouse CI](../13-dev-stack-devops/README.md#ch-lighthouse-ci), [squirrelscan](../06-ui-ux-design/README.md#ux-squirrelscan) | [open-seo](../36-self-hosting-homelab/README.md#chuyen-open-seo), [claude-seo](../20-claude-plugins-ecosystem/README.md#3z-hồ-sơ-agricidanielclaude-seo-claude-seo-plugin-audit-seo-và-geo-cho-claude-code-26-skill--19-agent--1077-test-ảnh-readme-người-dùng-gửi-đọc-mã-5112026), [marketingskills](../20-claude-plugins-ecosystem/README.md#3zb-kiểm-ảnh-8-plugin-8-kỹ-năng-8-mcp-bộ-cài-sẵn-cho-claude-ảnh-phandonggiang-người-dùng-gửi-đọc-mã-8112026) |
| AEO | Dữ liệu có cấu trúc FAQPage/QAPage/Speakable của schema.org; [llms.txt](../16-docs-tools/README.md#ch-llms-txt) (đề xuất, chưa phải chuẩn) | `dualmark verify` (điểm conformance cho bản markdown) | [Dualmark](#seo-dualmark), [geo-seo-claude](#seo-geo-seo-claude) |
| GEO | [GEO / GEO-bench](#seo-geo-paper), [AutoGEO](#seo-autogeo) | GEO score (độ hiển thị) và GEU score (độ hữu ích) của AutoGEO | [Elmo](#seo-elmo) đo mention/citation; [geo-seo-claude](#seo-geo-seo-claude) audit; [GEOFlow](#seo-geoflow) sản xuất nội dung (thận trọng) |
| AIO | Google "AI features and your website" và hướng dẫn tối ưu cho tính năng AI tạo sinh; danh sách bot và dải IP chính thức của từng nhà cung cấp | Đối chiếu log máy chủ với dải IP chính thức | [GEOInflow](#seo-geoinflow) (log crawler AI + referral AI), Search Console |
| SXO | Core Web Vitals; WCAG 2.2 | Lighthouse, [web-quality-skills](../06-ui-ux-design/README.md#ch-web-quality-skills) | [PostHog](#posthog), [GrowthBook](#growthbook), [OpenReplay](#openreplay), [Formbricks](#formbricks), [Umami](#anhkysuai-2026-11-23-umami) |

Cột "Công cụ" của SXO chính là phần đầu mục này: CRO và giữ chân là bài toán thí nghiệm có guardrail (§1, §3), không phải checklist SEO.

<a id="seo-geo-paper"></a>

### GEO: Generative Engine Optimization (GEO-optim)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/GEO-optim/GEO |
| Loại | Nghiên cứu gốc + benchmark (lớp chuẩn) |
| License | Apache-2.0 (LICENSE) |
| Phiên bản đã đọc | `c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888` (commit 2025-10-29) |
| Kiểm chứng | 2026-11-29; code-read; đã đọc README, LICENSE, `src/run_geo.py`, `src/geo_functions.py`, `src/generative_le.py` (phần đầu); chưa chạy |
| ★ (ngày) | 355 ★ (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - Định nghĩa GEO và cách đo "impression" của một nguồn trong câu trả lời sinh ra (vị trí và số từ được dùng, `impression_wordpos_count_simple`).<br>- Chín phép biến đổi nội dung có tên rõ trong `GEO_METHODS`: fluent, unique words, authoritative, more quotes, citing credible sources, simple language, technical terms, statistics, và một phép "SEO" truyền thống làm đối chứng.<br>- Dataset GEO-bench trên Hugging Face để người khác so cùng thước đo. |
| Hạn chế / rủi ro | Engine là mô phỏng bằng `gpt-3.5-turbo-16k` qua API OpenAI cũ (`openai.ChatCompletion`), không phải ChatGPT/Perplexity/Google thật; con số "tới 40%" chỉ đúng trong thiết lập đó. Mã nghiên cứu, không có CI, commit cuối 10/2025. |
| So với | AutoGEO (cùng bài toán, rút quy tắc tự động); Elmo (đo trên engine thật) |
| Nguồn | [README.md](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/README.md) · [LICENSE](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/LICENSE) · [run_geo.py](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/src/run_geo.py) · [geo_functions.py](https://github.com/GEO-optim/GEO/blob/c9e985f2bc4b539a01e8e9d226ff2a3d8d29a888/src/geo_functions.py) · [arXiv 2311.09735](https://arxiv.org/abs/2311.09735) |

<a id="seo-autogeo"></a>

### AutoGEO (CMU)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/cxcscmu/AutoGEO |
| Loại | Nghiên cứu (ICLR 2026): rút quy tắc ưa thích của engine và viết lại tài liệu |
| License | MIT (LICENSE); trong repo có sẵn thư mục `LLaMA-Factory/` và `open-r1/` của bên thứ ba, giữ license riêng |
| Phiên bản đã đọc | `49456df236774ea24087c44f45e9e52005b8e6a4` (commit 2026-06-13) |
| Kiểm chứng | 2026-11-29; docs-read; đã đọc README, LICENSE, cây thư mục `autogeo/`; chưa chạy |
| ★ (ngày) | 239 ★ (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - Đo hai chiều cùng lúc: **GEO score** (độ hiển thị) và **GEU score** (chất lượng trích dẫn, độ phủ ý chính, chất lượng câu trả lời), nên tối ưu không được làm hỏng câu trả lời của engine.<br>- Hai bản: AutoGEO_API dùng prompt với quy tắc đã rút; AutoGEO_Mini là model 1.7B huấn luyện bằng GRPO, có checkpoint cho E-commerce, GEO-Bench, Researchy-GEO.<br>- README nói rõ: đổi engine hay lĩnh vực thì phải rút lại quy tắc và huấn luyện lại. |
| Hạn chế / rủi ro | Cần API key của nhà cung cấp model (`keys.env`); huấn luyện Mini cần GPU. Là mã nghiên cứu, không có CI. |
| So với | GEO (bài gốc); geo-seo-claude (luật viết tay, không học từ engine) |
| Nguồn | [README.md](https://github.com/cxcscmu/AutoGEO/blob/49456df236774ea24087c44f45e9e52005b8e6a4/README.md) · [LICENSE](https://github.com/cxcscmu/AutoGEO/blob/49456df236774ea24087c44f45e9e52005b8e6a4/LICENSE) · [arXiv 2510.11438](https://arxiv.org/abs/2510.11438) |

<a id="seo-geo-seo-claude"></a>

### geo-seo-claude

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/zubair-trabzada/geo-seo-claude |
| Loại | Skill Claude Code: audit GEO trước, SEO sau |
| License | MIT (LICENSE, Zubair Trabzada) |
| Phiên bản đã đọc | `989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c` (commit 2026-10-05) |
| Kiểm chứng | 2026-11-29; code-read; đã đọc README, LICENSE, `install.sh`, `scripts/citability_scorer.py`, `scripts/fetch_page.py` (phần đầu), danh sách skill/agent/test; chưa chạy |
| ★ (ngày) | 11.911 ★ (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - 15 skill (`geo-audit`, `geo-citability`, `geo-crawlers`, `geo-llmstxt`, `geo-schema`, `geo-brand-mentions`…) và 5 subagent chạy song song cho `/geo audit <url>`.<br>- `citability_scorer.py` chấm từng đoạn theo độ tự đủ nghĩa, mẫu câu trả lời, mật độ số liệu: dễ đọc, dễ sửa.<br>- Cài vào venv riêng `~/.claude/skills/geo/.venv`, không đụng Python hệ thống. |
| Hạn chế / rủi ro | Điểm citability là **luật viết tay**, ngưỡng "134–167 từ" ghi "based on research" nhưng không dẫn nguồn. `fetch_page.py` giả User-Agent của GPTBot, ClaudeBot, PerplexityBot để xem site trả gì: kết quả không chứng minh bot thật được phép, và giả UA có thể trái điều khoản site. Cài bằng `curl … main/install.sh \| bash`, không ghim commit. CI chỉ có workflow `star-history.yml`; hai file test không chạy tự động. Có skill `geo-prospect`, `geo-proposal`, `crm_dashboard.py`: một phần là bộ bán dịch vụ agency. README đưa số liệu thị trường không nguồn. |
| So với | [claude-seo](../20-claude-plugins-ecosystem/README.md#3z-hồ-sơ-agricidanielclaude-seo-claude-seo-plugin-audit-seo-và-geo-cho-claude-code-26-skill--19-agent--1077-test-ảnh-readme-người-dùng-gửi-đọc-mã-5112026) (rộng hơn, có test và chặn SSRF), Ryze open-seo-mcp-skills |
| Nguồn | [README.md](https://github.com/zubair-trabzada/geo-seo-claude/blob/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/README.md) · [LICENSE](https://github.com/zubair-trabzada/geo-seo-claude/blob/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/LICENSE) · [install.sh](https://github.com/zubair-trabzada/geo-seo-claude/blob/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/install.sh) · [citability_scorer.py](https://github.com/zubair-trabzada/geo-seo-claude/blob/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/scripts/citability_scorer.py) · [fetch_page.py](https://github.com/zubair-trabzada/geo-seo-claude/blob/989cae01e8ebbc42a9ec798eb9e7cb423f5ec89c/scripts/fetch_page.py) |

<a id="seo-elmo"></a>

### Elmo

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/elmohq/elmo |
| Loại | Nền tảng tự host đo độ hiển thị trên AI (AEO/GEO/LLMO) |
| License | MIT (LICENSE.md, Blue Whale Software, LLC); đóng góp phải ký CLA kiểu Apache |
| Phiên bản đã đọc | `d8dda67d28bd9ef6f3127c544351246d5babe367` (commit 2026-11-25) |
| Kiểm chứng | 2026-11-29; code-read; đã đọc README, LICENSE.md, CLA.md, `apps/web/src/lib/posthog.ts`, `apps/web/src/server/config.ts`, danh sách workflow; chưa chạy |
| ★ (ngày) | 771 ★ (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - Định nghĩa chỉ số rõ: visibility = tỉ lệ lượt chạy có nhắc tới bạn; sentiment tích cực 100, trung tính/hỗn hợp 50, tiêu cực 0; position = thứ hạng trung bình giữa các công ty được nêu. Câu trả lời thô lưu trong PostgreSQL nên mọi con số tính lại được.<br>- Theo dõi cả **query fan-out** (các truy vấn web engine chạy trước khi trả lời) và URL được trích, nhóm theo miền.<br>- Có REST API, SDK TypeScript/Python và MCP server; workflow `evals`, `e2e`, `license-check`, `test-providers`. |
| Hạn chế / rủi ro | Lấy câu trả lời bằng cách **scrape ứng dụng tiêu dùng thật** (ChatGPT, Google AI Mode/Overviews, Gemini) qua nhà cung cấp như Cloro (link affiliate trong README): chi phí, độ ổn định và điều khoản dịch vụ của engine là rủi ro của người vận hành. Bản tự host **mặc định gắn khoá PostHog của Elmo** (gửi tới `var.elmohq.com`, autocapture), chỉ tải sau khi người dùng đồng ý cookie; tắt bằng `DISABLE_TELEMETRY`. Có bản Cloud trả phí. |
| So với | Profound, Peec, Otterly (đóng); GEOInflow (đo phía site chứ không hỏi engine) |
| Nguồn | [README.md](https://github.com/elmohq/elmo/blob/d8dda67d28bd9ef6f3127c544351246d5babe367/README.md) · [LICENSE.md](https://github.com/elmohq/elmo/blob/d8dda67d28bd9ef6f3127c544351246d5babe367/LICENSE.md) · [CLA.md](https://github.com/elmohq/elmo/blob/d8dda67d28bd9ef6f3127c544351246d5babe367/CLA.md) · [posthog.ts](https://github.com/elmohq/elmo/blob/d8dda67d28bd9ef6f3127c544351246d5babe367/apps/web/src/lib/posthog.ts) · [config.ts](https://github.com/elmohq/elmo/blob/d8dda67d28bd9ef6f3127c544351246d5babe367/apps/web/src/server/config.ts) |

<a id="seo-geoinflow"></a>

### GEOInflow

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/yaojingang/GEOInflow |
| Loại | Phân tích web và crawler AI tự host (bản phát triển từ Umami) |
| License | MIT (LICENSE giữ bản quyền Umami Software 2022); THIRD_PARTY_NOTICES.md liệt kê ECharts (Apache-2.0), DB-IP Lite (CC BY 4.0), GeoLite2 tuỳ chọn (điều khoản MaxMind) |
| Phiên bản đã đọc | `7007a2f533e689031b1ebddfe88e80daa005e330` (commit 2026-11-14, bản 1.2.0) |
| Kiểm chứng | 2026-11-29; code-read; đã đọc README, LICENSE, THIRD_PARTY_NOTICES.md, `src/app/api/scripts/telemetry/route.ts`, `src/lib/constants.ts` (dòng telemetry), danh sách `config/liekan/` và workflow; chưa chạy |
| ★ (ngày) | 884 ★ (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - Tách **UA khai báo, khớp dải IP chính thức, DNS/edge** thành ba bằng chứng riêng; README nói UA một mình không đủ xác nhận bot (`config/liekan/bot-ranges.json` ghi URL nguồn và ngày lấy).<br>- Phân loại mục đích truy cập: huấn luyện, tìm kiếm AI, do người dùng kích hoạt; nhập sitemap/CSV để đo trang quan trọng nào **chưa** được crawler AI ghé.<br>- Câu kỷ luật đáng chép: log crawl chỉ chứng minh đã truy cập; index, huấn luyện, trích dẫn và khách hàng mỗi thứ cần bằng chứng riêng. |
| Hạn chế / rủi ro | Giữ **pixel telemetry của Umami** (`i.umami.is/a.png?v=<phiên bản>`) khi chạy production; tắt bằng `DISABLE_TELEMETRY` hoặc `PRIVATE_MODE`. Đội phát hành là 猎看科技 và một đơn vị GEO thuộc Báo Bắc Kinh; nhiều tài liệu tham khảo chỉ có tiếng Trung. Điều khiển Cloudflare cần credential Zone riêng. |
| So với | [Umami](#anhkysuai-2026-11-23-umami) (upstream), [Plausible](#anhkysuai-2026-11-23-plausible-analytics); Elmo (hỏi engine thay vì đọc log) |
| Nguồn | [README.md](https://github.com/yaojingang/GEOInflow/blob/7007a2f533e689031b1ebddfe88e80daa005e330/README.md) · [LICENSE](https://github.com/yaojingang/GEOInflow/blob/7007a2f533e689031b1ebddfe88e80daa005e330/LICENSE) · [THIRD_PARTY_NOTICES.md](https://github.com/yaojingang/GEOInflow/blob/7007a2f533e689031b1ebddfe88e80daa005e330/THIRD_PARTY_NOTICES.md) · [telemetry/route.ts](https://github.com/yaojingang/GEOInflow/blob/7007a2f533e689031b1ebddfe88e80daa005e330/src/app/api/scripts/telemetry/route.ts) · [constants.ts](https://github.com/yaojingang/GEOInflow/blob/7007a2f533e689031b1ebddfe88e80daa005e330/src/lib/constants.ts) |

<a id="seo-dualmark"></a>

### Dualmark (Dodo Payments)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/dodopayments/dualmark |
| Loại | Hạ tầng AEO: mỗi trang có bản markdown cùng URL, chọn bằng content negotiation |
| License | Apache-2.0 (LICENSE, NOTICE) |
| Phiên bản đã đọc | `986d791ddfced3965d2fefaa235ac7bac2bb27b7` (commit 2026-09-15) |
| Kiểm chứng | 2026-11-29; code-read; đã đọc README, LICENSE, `spec/content-negotiation.md`, `spec/ai-bot-detection.md`, `spec/README.md` (phần header), `ci.yml`, `conformance.yml`; chưa chạy |
| ★ (ngày) | 127 ★ (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - Có **đặc tả viết theo MUST/SHOULD** (`spec/`): `Accept: text/markdown` trả bản markdown, bắt buộc `Vary: Accept`, HTML quảng bá bản kia qua `Link: rel="alternate"; type="text/markdown"`, bản markdown gắn `X-Robots-Tag: noindex` để không tranh index với HTML.<br>- `dualmark verify` chấm điểm theo bảng conformance; workflow `conformance.yml` build ví dụ Astro và kiểm bằng máy.<br>- Adapter cho Astro, Next.js, SvelteKit, Nuxt, Cloudflare, Vercel, Netlify, Fastly, Deno; tự sinh `llms.txt`. |
| Hạn chế / rủi ro | Phần mở rộng **tuỳ chọn** trả markdown theo User-Agent của bot AI (registry 25 bot): đặc tả yêu cầu vẫn tôn trọng `Accept: text/html` và đặt `Vary: User-Agent, Accept`, nhưng nếu bản markdown khác nội dung HTML thì chạm định nghĩa cloaking của Google; giữ nội dung tương đương và ưu tiên negotiation bằng `Accept`. Đây là đặc tả của một công ty, chưa phải chuẩn IETF/W3C; chưa có bằng chứng engine nào ưu tiên bản markdown. |
| So với | [llms.txt](../16-docs-tools/README.md#ch-llms-txt), [docs.page](../16-docs-tools/README.md#nt-docs-page) |
| Nguồn | [README.md](https://github.com/dodopayments/dualmark/blob/986d791ddfced3965d2fefaa235ac7bac2bb27b7/README.md) · [LICENSE](https://github.com/dodopayments/dualmark/blob/986d791ddfced3965d2fefaa235ac7bac2bb27b7/LICENSE) · [content-negotiation.md](https://github.com/dodopayments/dualmark/blob/986d791ddfced3965d2fefaa235ac7bac2bb27b7/spec/content-negotiation.md) · [ai-bot-detection.md](https://github.com/dodopayments/dualmark/blob/986d791ddfced3965d2fefaa235ac7bac2bb27b7/spec/ai-bot-detection.md) · [ci.yml](https://github.com/dodopayments/dualmark/blob/986d791ddfced3965d2fefaa235ac7bac2bb27b7/.github/workflows/ci.yml) · [conformance.yml](https://github.com/dodopayments/dualmark/blob/986d791ddfced3965d2fefaa235ac7bac2bb27b7/.github/workflows/conformance.yml) |

<a id="seo-geoflow"></a>

### GEOFlow

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/yaojingang/GEOFlow |
| Loại | Hệ vận hành nội dung GEO: nhập tri thức, viết bài bằng AI, cổng chất lượng, duyệt tay, phân phối nhiều site |
| License | AGPL-3.0 only (LICENSE, NOTICE); phiên bản trước khi đổi license vẫn theo Apache-2.0; tác giả bán license thương mại thay thế; đóng góp phải ký CLA |
| Phiên bản đã đọc | `6976eec849cc8be7829f15723c600b111552d99c` (commit 2026-11-14, bản 3.2.1) |
| Kiểm chứng | 2026-11-29; code-read; đã đọc README, LICENSE, NOTICE, CLA.md (phần đầu), `ci.yml`, `config/geoflow.php` (telemetry), `AnonymousUsageTelemetry.php` (phần đầu); chưa chạy |
| ★ (ngày) | 4.223 ★ (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - Chuỗi có **cổng chất lượng AI rồi người duyệt** trước khi xuất bản, lưu nguồn tri thức, cấu hình tác vụ, lần gọi model và bằng chứng kiểm để truy lại.<br>- Telemetry ẩn danh **tắt mặc định** (`GEOFLOW_TELEMETRY_ENABLED=false`, endpoint rỗng).<br>- CI: `composer validate --strict`, `pint --test`, kiểm độ phủ quản trị. |
| Hạn chế / rủi ro | Công cụ sản xuất và phân phối bài hàng loạt sang nhiều site: dùng sai là đúng mô tả **scaled content abuse** của Google. AGPL-3.0: chạy bản sửa đổi như dịch vụ mạng thì phải công khai mã. Ứng dụng PHP/Laravel lớn (khoảng 3.700 file). |
| So với | Elmo, GEOInflow (đo, không sản xuất nội dung) |
| Nguồn | [README.md](https://github.com/yaojingang/GEOFlow/blob/6976eec849cc8be7829f15723c600b111552d99c/README.md) · [LICENSE](https://github.com/yaojingang/GEOFlow/blob/6976eec849cc8be7829f15723c600b111552d99c/LICENSE) · [NOTICE](https://github.com/yaojingang/GEOFlow/blob/6976eec849cc8be7829f15723c600b111552d99c/NOTICE) · [ci.yml](https://github.com/yaojingang/GEOFlow/blob/6976eec849cc8be7829f15723c600b111552d99c/.github/workflows/ci.yml) · [geoflow.php](https://github.com/yaojingang/GEOFlow/blob/6976eec849cc8be7829f15723c600b111552d99c/config/geoflow.php) |

<a id="seo-ryze-open-seo-mcp-skills"></a>

### Open SEO MCP Skills (Ryze)

| Thuộc tính | Giá trị |
|---|---|
| Repo | https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills |
| Loại | 8 SKILL.md SEO/GEO cho Claude, chạy trên connector MCP đóng của Ryze |
| License | MIT (LICENSE, Ryze AI) cho các skill; máy chủ MCP không mở mã |
| Phiên bản đã đọc | `f587b0a69dc1ed92b65cdb241e4f14985b1031fd` (commit 2026-10-27) |
| Kiểm chứng | 2026-11-29; docs-read; đã đọc README, LICENSE và danh sách 14 file (8 SKILL.md, `.claude-plugin/`, `install.sh`), chưa mở nội dung từng SKILL.md; chưa chạy |
| ★ (ngày) | 10.697 ★, 406 fork (2026-11-29, GitHub search API) |
| Vì sao đáng tham khảo | - Hướng ngược với các tool "mở" bọc DataForSEO: lấy thứ hạng thật từ Search Console, lưu lượng (cả referral AI) từ GA4, volume từ Keyword Planner.<br>- Ví dụ gọn về cách đóng gói skill + MCP thành plugin marketplace. |
| Hạn chế / rủi ro | Phần "open source" chỉ là lớp prompt; dữ liệu đi qua `connector.get-ryze.ai` và người dùng phải cấp OAuth Search Console, GA4, tài khoản quảng cáo cho bên thứ ba. README dày link UTM tới sản phẩm trả phí. Số sao rất lớn so với repo 14 file tạo 2 tháng trước, chỉ 4 issue: không dùng sao làm tín hiệu chất lượng **(chưa xác minh nguồn gốc lượt sao)**. |
| So với | [open-seo](../36-self-hosting-homelab/README.md#chuyen-open-seo) (tự host, mở mã), [claude-seo](../20-claude-plugins-ecosystem/README.md#3z-hồ-sơ-agricidanielclaude-seo-claude-seo-plugin-audit-seo-và-geo-cho-claude-code-26-skill--19-agent--1077-test-ảnh-readme-người-dùng-gửi-đọc-mã-5112026) |
| Nguồn | [README.md](https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills/blob/f587b0a69dc1ed92b65cdb241e4f14985b1031fd/README.md) · [LICENSE](https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills/blob/f587b0a69dc1ed92b65cdb241e4f14985b1031fd/LICENSE) · [install.sh](https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills/blob/f587b0a69dc1ed92b65cdb241e4f14985b1031fd/install.sh) |

### Stack gợi ý theo năm trụ

1. **Nền SEO trước:** cho Googlebot và các bot tìm kiếm AI crawl được (robots.txt, CDN), sitemap, structured data đúng schema.org, Lighthouse CI chặn hồi quy Core Web Vitals; audit bằng claude-seo hoặc squirrelscan.
2. **Chọn chính sách bot rõ ràng:** tách bot huấn luyện (GPTBot, ClaudeBot, Google-Extended…) khỏi bot tìm kiếm và bot do người dùng gọi (OAI-SearchBot, Claude-SearchBot, PerplexityBot, ChatGPT-User…); xác minh bằng dải IP chính thức như GEOInflow, đừng tin UA.
3. **Nội dung trả lời được:** đoạn tự đủ nghĩa, có số liệu và nguồn (khớp các phép biến đổi của GEO), nhưng đo bằng cặp chỉ số kiểu AutoGEO (độ hiển thị và độ hữu ích) thay vì tối đa hoá một điểm luật viết tay.
4. **Đo trên engine thật:** Elmo (hỏi engine, đo mention/citation/share of voice) kết hợp log crawler và referral AI phía site (GEOInflow, Umami, Plausible) và Search Console.
5. **SXO là thí nghiệm:** đo chuyển đổi và giữ chân bằng PostHog/GrowthBook với guardrail (§3, §5), không kết luận từ thay đổi thứ hạng.
6. **Cổng chính sách trước khi tự động hoá nội dung:** mọi pipeline sinh bài (GEOFlow hay agent tự viết) phải qua duyệt người, giới hạn số lượng và kiểm theo cloaking/scaled content abuse.

**Nguồn §này:** permalink trong từng hồ sơ; [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) · [Google: tối ưu cho tính năng AI tạo sinh](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) · [Google: chính sách spam](https://developers.google.com/search/docs/essentials/spam-policies) · [Google Search Central blog 3/2024](https://developers.google.com/search/blog/2024/03/core-update-spam-policies) · [arXiv 2311.09735](https://arxiv.org/abs/2311.09735) · [arXiv 2510.11438](https://arxiv.org/abs/2510.11438).
