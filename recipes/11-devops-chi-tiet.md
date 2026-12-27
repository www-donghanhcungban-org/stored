# 11 · DevOps theo từng loại việc

Hạng mục `devops` tách thành 17 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 11](11-phat-hanh-van-hanh.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất, hãy đo lại trên hệ thống của bạn. Công cụ là thứ nên thử trước; kho chưa cài chạy chúng.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Từ máy dev tới gói | [1 Môi trường dev](#1-môi-trường-dev) · [2 Image container](#2-image-container) · [3 CI](#3-ci) · [4 An toàn chuỗi cung ứng](#4-an-toàn-chuỗi-cung-ứng) |
| Đưa lên thật | [5 Phiên bản, nhật ký thay đổi](#5-phiên-bản-và-nhật-ký-thay-đổi) · [6 Triển khai, lùi lại](#6-triển-khai-và-lùi-lại) · [7 Cấu hình, bí mật](#7-cấu-hình-và-bí-mật) |
| Hạ tầng | [8 Một máy chủ](#8-một-máy-chủ-hoặc-paas-tự-host) · [9 Hạ tầng bằng mã](#9-hạ-tầng-bằng-mã) · [10 Kubernetes](#10-kubernetes) · [11 Mạng, HTTPS](#11-mạng-tên-miền-và-https) |
| Giữ cho chạy | [12 Quan sát](#12-quan-sát) · [13 Cảnh báo, SLO](#13-cảnh-báo-và-slo) · [14 Backup](#14-backup-và-khôi-phục) · [15 Sự cố](#15-xử-lý-sự-cố) · [16 Bản vá, nâng cấp](#16-bản-vá-và-nâng-cấp) · [17 Chi phí](#17-chi-phí) |

**Thứ tự cho dự án mới, một máy chủ:** 1 → 3 → 2 → 7 → 8 → 11 → 14 → 6 → 13. Kubernetes không nằm trong đường này.

## Từ máy dev tới gói

### 1. Môi trường dev

1. **Chuẩn bị:** phiên bản ngôn ngữ, CSDL, công cụ mà bản thật đang dùng.
2. **Bắt đầu từ:** [jdx/mise](../13-dev-stack-devops/README.md#factory-2026-11-04-mise) khóa phiên bản công cụ, [docker/compose](../32-platform-delivery-engineering/README.md#anhkysuai-docker-compose) chạy CSDL và hàng đợi.
3. **Làm:** một lệnh cài → một lệnh chạy → dữ liệu mẫu → một lệnh kiểm giống CI.
4. **Đạt khi:** người mới, hoặc agent trên máy sạch, chạy được trong 30 phút chỉ bằng README.
5. **Bàn giao:** README có lệnh thật và lỗi hay gặp; tệp mẫu biến môi trường không chứa bí mật.
6. **Theo dõi:** mỗi người mới gặp vướng gì thì sửa ngay chỗ đó.

**Hay hỏng:** "máy tôi chạy được"; dùng SQLite ở dev, Postgres ở bản thật; dữ liệu mẫu là bản sao dữ liệu khách.

### 2. Image container

1. **Chuẩn bị:** lệnh dựng, lệnh chạy, cổng, tệp cần ghi.
2. **Bắt đầu từ:** Dockerfile nhiều tầng: tầng dựng riêng, tầng chạy chỉ chứa thứ cần.
3. **Làm:** theo [hướng dẫn của Docker](https://docs.docker.com/build/building/best-practices/): nhiều tầng → `.dockerignore` → ghim image nền bằng digest → chạy bằng người dùng không phải root → dựng lại thường xuyên để nhận bản vá. Xem tầng thừa bằng [wagoodman/dive](../32-platform-delivery-engineering/README.md#anhkysuai-wagoodman-dive).
4. **Đạt khi:** [aquasecurity/trivy](../12-ai-security-guardrails/README.md#ch-trivy) không còn lỗ hổng nghiêm trọng đã có bản vá (ghim Action theo SHA và kiểm mã băm bản tải về: Trivy từng bị cài cửa hậu 3/2026, xem [bảo mật mục 8](09-bao-mat-chi-tiet.md#8-chuỗi-cung-ứng-và-ci)); không có bí mật trong tầng nào; dừng êm khi nhận tín hiệu tắt.
5. **Bàn giao:** image gắn mã commit, danh sách thành phần từ [anchore/syft](../12-ai-security-guardrails/README.md#ch-syft).
6. **Theo dõi:** cỡ image, tuổi image nền; tự động mở PR khi digest mới.

**Hay hỏng:** ghim digest rồi quên cập nhật; `COPY . .` kéo theo `.env`; truyền khóa bằng `ARG`; dùng thẻ `latest`.

### 3. CI

1. **Chuẩn bị:** danh sách kiểm bắt buộc, thời gian chờ chấp nhận được.
2. **Bắt đầu từ:** chạy đúng lệnh gate đang có ở máy dev, không viết luật riêng cho CI.
3. **Làm:** việc nhanh trước (định dạng, kiểu) → test song song → dựng gói một lần → lưu gói để các bước sau dùng lại → bộ nhớ đệm có khóa đúng.
4. **Đạt khi:** PR có kết quả trong khoảng 10 phút; cố ý làm hỏng từng cổng thì CI đỏ; lỗi đọc được nguyên nhân mà không cần chạy lại.
5. **Bàn giao:** cổng bắt buộc đặt ở luật nhánh, không chỉ ở thói quen.
6. **Theo dõi:** thời gian phân vị 95, tỷ lệ chạy lại rồi xanh, phút CI theo tháng.

**Hay hỏng:** `continue-on-error` che lỗi; cổng bị bỏ qua vẫn hiện xanh; chạy lại tới khi xanh; bộ nhớ đệm sai khóa cho kết quả cũ.

### 4. An toàn chuỗi cung ứng

1. **Chuẩn bị:** danh sách action, gói, image và quyền của từng khóa trong CI.
2. **Bắt đầu từ:** [zizmorcore/zizmor](../31-software-supply-chain-security/README.md#ch-zizmor) và [rhysd/actionlint](../13-dev-stack-devops/README.md#ch-actionlint) trên thư mục workflow.
3. **Làm:** `GITHUB_TOKEN` chỉ đọc theo mặc định → ghim action bằng SHA đầy đủ hoặc lockfile ([github/gh-actions-lock](../31-software-supply-chain-security/README.md#nt-gh-actions-lock)) → khóa phiên bản gói, cài đúng theo tệp khóa → chờ vài ngày trước khi nhận bản gói mới, trừ bản vá bảo mật → đăng nhập nhà cung cấp bằng OIDC thay khóa dài hạn → ký gói bằng [sigstore/cosign](../12-ai-security-guardrails/README.md#ch-cosign).
4. **Đạt khi:** PR từ người lạ không đọc được bí mật; nơi triển khai từ chối gói không có chữ ký đúng.
5. **Bàn giao:** danh sách thành phần đi kèm mỗi bản, cách thu hồi khi một gói bị cài mã độc.
6. **Theo dõi:** [google/osv-scanner](../12-ai-security-guardrails/README.md#ch-osv-scanner) hằng ngày trên bản **đang chạy**, không chỉ trên nhánh chính.

**Hay hỏng:** chèn tiêu đề PR thẳng vào lệnh shell; chạy mã của PR lạ trong ngữ cảnh có bí mật; ký mọi thứ nhưng không nơi nào kiểm.

## Đưa lên thật

### 5. Phiên bản và nhật ký thay đổi

1. **Chuẩn bị:** ai dùng sản phẩm, điều gì được coi là phá vỡ.
2. **Bắt đầu từ:** [googleapis/release-please](../13-dev-stack-devops/README.md#ch-release-please); nhiều gói trong một repo thì [changesets/changesets](../32-platform-delivery-engineering/README.md#n2-changesets); tệp chạy đa nền tảng thì [goreleaser/goreleaser](../13-dev-stack-devops/README.md#goreleaser).
3. **Làm:** commit theo quy ước → máy đề xuất số phiên bản → người sửa lời cho dễ hiểu → gắn thẻ → phát hành từ CI.
4. **Đạt khi:** từ bản đang chạy lần ra đúng commit; người dùng đọc nhật ký biết mình phải làm gì.
5. **Bàn giao:** ghi chú phát hành: có gì mới, phá vỡ gì, cách nâng cấp, cách lùi.
6. **Theo dõi:** số người còn ở bản cũ và lý do.

**Hay hỏng:** chép nguyên danh sách commit; sửa lại thẻ đã phát hành; thay đổi phá vỡ nằm ở bản vá nhỏ.

### 6. Triển khai và lùi lại

1. **Chuẩn bị:** gói đã kiểm, migration tương thích hai chiều, chỉ số quyết định đi tiếp hay lùi.
2. **Bắt đầu từ:** bấm giờ một lần lùi ở môi trường thử, trước khi cần thật.
3. **Làm:** cùng một gói đi từ thử lên thật → kiểm nhanh sau khi lên → mở dần 1% → 10% → 100% → tự dừng khi lỗi tăng → bật tính năng bằng cờ, tách khỏi triển khai.
4. **Đạt khi:** lùi xong trong vài phút bằng một lệnh; người đang dùng không bị ngắt giữa chừng.
5. **Bàn giao:** ai triển khai, bản nào, lúc nào, tự ghi vào một chỗ.
6. **Theo dõi:** so lỗi và độ trễ trước, sau mỗi lần; [5 chỉ số DORA](11-phat-hanh-van-hanh.md#thế-nào-là-đạt).

**Hay hỏng:** dựng lại gói cho bản thật; migration xóa cột đi cùng mã mới nên không lùi được; triển khai chiều thứ sáu rồi tắt máy.

### 7. Cấu hình và bí mật

1. **Chuẩn bị:** danh sách khóa: dùng ở đâu, ai cấp, hết hạn khi nào.
2. **Bắt đầu từ:** quét toàn bộ lịch sử bằng [gitleaks/gitleaks](../12-ai-security-guardrails/README.md#ch-gitleaks). Khóa đã lộ thì **thu hồi**, xóa khỏi git là chưa đủ.
3. **Làm:** cấu hình nằm ngoài gói → bí mật mã hóa trong git bằng [getsops/sops](../31-software-supply-chain-security/README.md#anhkysuai-getsops-sops), hoặc kho riêng [openbao/openbao](../34-backend-data-identity-integration/README.md#nt-openbao-openbao), [Infisical/infisical](../31-software-supply-chain-security/README.md#chuyen-infisical) → mỗi môi trường một bộ khóa → ứng dụng thiếu cấu hình thì dừng ngay lúc khởi động.
4. **Đạt khi:** đổi được một khóa mà không dừng dịch vụ; nhật ký, thông báo lỗi và bản dựng phía trình duyệt không chứa khóa.
5. **Bàn giao:** quy trình đổi khóa khi có người nghỉ; ai mở được kho khi người giữ chính vắng.
6. **Theo dõi:** khóa sắp hết hạn, khóa không ai dùng, lần đọc bất thường.

**Hay hỏng:** một khóa dùng cho mọi nơi; gửi khóa qua chat; giá trị mặc định "tạm" chạy luôn ở bản thật.

## Hạ tầng

### 8. Một máy chủ hoặc PaaS tự host

1. **Chuẩn bị:** số người dùng, dung lượng, thời gian dừng chấp nhận được, ai trực.
2. **Bắt đầu từ:** một máy, [coollabsio/coolify](../36-self-hosting-homelab/README.md#anhkysuai-coollabsio-coolify) hoặc [dokku/dokku](../36-self-hosting-homelab/README.md#anhkysuai-dokku-dokku), sau [caddyserver/caddy](../32-platform-delivery-engineering/README.md#chuyen-caddy).
3. **Làm:** tài khoản riêng, đăng nhập bằng khóa → tường lửa chỉ mở cổng web → tự cập nhật bản vá bảo mật → giới hạn bộ nhớ từng dịch vụ → xoay vòng nhật ký → backup ra nơi khác.
4. **Đạt khi:** khởi động lại máy thì mọi thứ tự lên; dựng máy mới từ tài liệu và backup trong thời gian đã hứa.
5. **Bàn giao:** một trang: máy ở đâu, vào thế nào, dịch vụ nào, khôi phục ra sao.
6. **Theo dõi:** ổ đĩa, bộ nhớ, chứng chỉ, và một nơi kiểm **từ bên ngoài** ([louislam/uptime-kuma](../36-self-hosting-homelab/README.md#chuyen-uptime-kuma) ở máy khác).

**Hay hỏng:** ổ đầy vì nhật ký; cổng CSDL mở ra internet (Docker có thể mở cổng vượt qua luật tường lửa của máy); bảng quản trị không có lớp đăng nhập.

### 9. Hạ tầng bằng mã

1. **Chuẩn bị:** tài nguyên đang có, ai được đổi, nơi lưu state.
2. **Bắt đầu từ:** [opentofu/opentofu](../32-platform-delivery-engineering/README.md#factory-opentofu-2026-11-04) với một môi trường thử; cấu hình bên trong máy thì [ansible/ansible](../32-platform-delivery-engineering/README.md#chuyen-ansible).
3. **Làm:** nhập tài nguyên có sẵn → tách state theo môi trường → CI tạo kế hoạch ở PR → người duyệt → áp **đúng** bản kế hoạch đã duyệt.
4. **Đạt khi:** chạy lại không có thay đổi; dựng được môi trường mới từ số không; xóa tài nguyên quan trọng bị chặn.
5. **Bàn giao:** state ở nơi chung, có khóa ghi, có backup. OpenTofu ghi rõ state [có thể chứa dữ liệu nhạy cảm và bản cục bộ là JSON không mã hóa](https://opentofu.org/docs/language/state/sensitive-data/); bật [mã hóa state](https://opentofu.org/docs/language/state/encryption/) thì mất khóa là mất state.
6. **Theo dõi:** chạy kế hoạch hằng đêm để phát hiện ai đó sửa tay.

**Hay hỏng:** đọc lướt kế hoạch, bỏ sót chữ "destroy"; một state cho tất cả; commit state vào git.

### 10. Kubernetes

1. **Chuẩn bị:** lý do cụ thể mà một máy chủ không đáp ứng, và người trực biết sửa cụm.
2. **Bắt đầu từ:** dịch vụ cụm được quản lý sẵn, hoặc [k3s-io/k3s](../32-platform-delivery-engineering/README.md#anhkysuai-k3s-io-k3s) khi tự dựng.
3. **Làm:** khai yêu cầu và trần tài nguyên → ba loại probe → từ hai bản trở lên, ở máy khác nhau → quyền tối thiểu, chặn mạng mặc định → triển khai bằng git với [argoproj/argo-cd](../32-platform-delivery-engineering/README.md#factory-argocd-2026-11-04). Vượt trần CPU thì bị làm chậm, [vượt trần bộ nhớ thì có thể bị kết thúc](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/).
4. **Đạt khi:** rút một máy ra khỏi cụm mà người dùng không thấy gì; probe "còn sống" **không** gọi CSDL. Tài liệu Kubernetes cảnh báo [liveness làm sai có thể gây sập dây chuyền](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/).
5. **Bàn giao:** toàn bộ khai báo trong git, cách dựng lại cụm, lịch nâng cấp.
6. **Theo dõi:** pod khởi động lại, bị giết vì bộ nhớ, tài nguyên khai thừa.

**Hay hỏng:** chọn Kubernetes cho ứng dụng 100 người dùng; `kubectl edit` ở bản thật; đặt CSDL vào cụm khi chưa ai diễn tập khôi phục.

### 11. Mạng, tên miền và HTTPS

1. **Chuẩn bị:** ai giữ tài khoản tên miền, sơ đồ cổng nào mở cho ai.
2. **Bắt đầu từ:** [caddyserver/caddy](../32-platform-delivery-engineering/README.md#chuyen-caddy), tự lấy và gia hạn chứng chỉ; định tuyến theo container thì [traefik/traefik](../32-platform-delivery-engineering/README.md#anhkysuai-traefik-traefik).
3. **Làm:** khóa chuyển tên miền và bật nhiều lớp → HTTPS mọi nơi → trang quản trị chỉ qua VPN → giới hạn tốc độ và cỡ yêu cầu → đặt đúng địa chỉ thật của người dùng phía sau proxy.
4. **Đạt khi:** quét từ ngoài chỉ thấy cổng định mở; gia hạn chứng chỉ đã chạy thử thành công.
5. **Bàn giao:** bảng DNS có chú thích từng bản ghi, ngày hết hạn tên miền.
6. **Theo dõi:** ngày hết hạn chứng chỉ **và** tên miền. Let's Encrypt rút mặc định còn [64 ngày từ 10/2/2027 và 45 ngày từ 16/2/2028](https://letsencrypt.org/2025/12/02/from-90-to-45), nên lịch gia hạn cứng 60 ngày sẽ không đủ; dùng ARI hoặc gia hạn khi đi được hai phần ba thời hạn.

**Hay hỏng:** tên miền đứng tên cá nhân đã nghỉ việc; tin tiêu đề `X-Forwarded-For` do client gửi; bật HSTS cho mọi tên miền con khi chưa kiểm.

## Giữ cho chạy

### 12. Quan sát

1. **Chuẩn bị:** 5 câu hỏi cần trả lời lúc 2 giờ sáng, ví dụ "ai bị ảnh hưởng, từ bao giờ".
2. **Bắt đầu từ:** nhật ký có cấu trúc kèm mã yêu cầu, và bắt lỗi bằng [getsentry/sentry](../33-reliability-observability-operations/README.md#anhkysuai-getsentry-sentry). Chỉ số: [prometheus/prometheus](../33-reliability-observability-operations/README.md#n2-prometheus), [grafana/grafana](../33-reliability-observability-operations/README.md#chuyen-grafana); gộp một chỗ: [SigNoz/signoz](../33-reliability-observability-operations/README.md#chuyen-signoz).
3. **Làm:** mỗi dịch vụ đo lượng gọi, lỗi, độ trễ → gắn phiên bản triển khai → nối vết qua hàng đợi → che dữ liệu riêng **trước** khi gửi. Dùng chuẩn OpenTelemetry để đổi nơi lưu không phải sửa mã; hiện nó hỗ trợ [vết, chỉ số, nhật ký và baggage](https://opentelemetry.io/docs/concepts/signals/).
4. **Đạt khi:** gây một lỗi giả, người không viết mã tìm ra nguyên nhân trong 15 phút chỉ từ bảng và nhật ký.
5. **Bàn giao:** một bảng chính cho mỗi dịch vụ, không phải ba mươi.
6. **Theo dõi:** chi phí lưu, nhãn có quá nhiều giá trị, bảng không ai mở.

**Hay hỏng:** đặt mã người dùng làm nhãn chỉ số; nhật ký chứa mật khẩu; chỉ xem trung bình, bỏ qua phân vị 95.

### 13. Cảnh báo và SLO

1. **Chuẩn bị:** hành trình quan trọng nhất của người dùng, mức họ chịu được.
2. **Bắt đầu từ:** một SLO cho một hành trình, sinh luật bằng [slok/sloth](../33-reliability-observability-operations/README.md#sloth-slo-generator).
3. **Làm:** đo từ phía người dùng → cảnh báo theo tốc độ đốt ngân sách lỗi ([ngưỡng ở trang nhóm](11-phat-hanh-van-hanh.md#thế-nào-là-đạt)) → việc định kỳ báo khi **không** chạy ([healthchecks/healthchecks](../33-reliability-observability-operations/README.md#n2-healthchecks)) → mỗi cảnh báo dẫn tới một trang hướng dẫn.
4. **Đạt khi:** mọi cuộc gọi đêm đều cần người làm gì đó ngay; đã tắt thử dịch vụ và thấy chuông reo.
5. **Bàn giao:** lịch trực, người dự phòng, cách tắt tạm có thời hạn.
6. **Theo dõi:** số cuộc gọi mỗi tuần, tỷ lệ báo nhầm; cảnh báo ba lần không ai làm gì thì xóa hoặc sửa.

**Hay hỏng:** gọi người vì CPU cao trong khi người dùng vẫn ổn; hệ thống cảnh báo nằm cùng máy với thứ nó theo dõi; đặt SLO 100%.

### 14. Backup và khôi phục

1. **Chuẩn bị:** được phép mất bao nhiêu phút dữ liệu, dừng bao lâu; danh sách mọi nơi có dữ liệu, gồm cả tệp và khóa mã hóa.
2. **Bắt đầu từ:** khôi phục bản đang có vào máy trống, **hôm nay**. Công cụ: [restic/restic](../09-engineering-checklists/README.md#operations-recovery-cost-evidence); cụm Kubernetes: [velero-io/velero](../09-engineering-checklists/README.md#operations-recovery-cost-evidence).
3. **Làm:** backup tự động, mã hóa → một bản ở tài khoản khác, không xóa được từ máy chính → CSDL dùng cách sao lưu nhất quán của nó, không chép thư mục đang chạy → kiểm tính toàn vẹn định kỳ.
4. **Đạt khi:** khôi phục xong, số dòng và tổng tiền khớp, thời gian nằm trong mức đã hứa. CISA khuyên giữ [bản backup ngoại tuyến, mã hóa và thường xuyên thử](https://www.cisa.gov/stopransomware/ransomware-guide), vì nhiều loại mã độc tìm xóa bản backup truy cập được.
5. **Bàn giao:** kịch bản khôi phục người khác làm theo được; khóa giải mã cất ở hai nơi.
6. **Theo dõi:** tuổi bản mới nhất, cỡ bản giảm bất thường, diễn tập mỗi quý.

**Hay hỏng:** coi bản sao trực tiếp là backup; lệnh backup lỗi im lặng nhiều tháng; mất khóa giải mã cùng với máy chủ.

### 15. Xử lý sự cố

1. **Chuẩn bị:** ai được gọi, kênh nào, trang trạng thái, quyền khẩn cấp.
2. **Bắt đầu từ:** khai sự cố **sớm**, rồi hỏi: vừa đổi gì? Lùi lại trước, tìm nguyên nhân sau. Nghi bị xâm nhập thì **chưa** lùi hay dựng lại: chụp bằng chứng trước, theo [ứng phó khi bị lộ](09-bao-mat-chi-tiet.md#17-ứng-phó-khi-bị-lộ).
3. **Làm:** một người chỉ huy, một nhóm thao tác, một người báo tin, theo [cách Google chia vai](https://sre.google/sre-book/managing-incidents/) → cầm máu → khôi phục → giữ bằng chứng → ghi dòng thời gian ngay trong lúc làm.
4. **Đạt khi:** người dùng hết bị ảnh hưởng, có số đo chứng minh, và dữ liệu sai đã được tìm hết.
5. **Bàn giao:** bản phân tích [không đổ lỗi cá nhân](https://sre.google/sre-book/postmortem-culture/): tác động, diễn biến, nguyên nhân, việc phải làm có người nhận và có hạn.
6. **Theo dõi:** việc khắc phục có xong đúng hạn không; sự cố lặp lại nghĩa là hàng rào chưa đúng chỗ.

**Hay hỏng:** năm người cùng sửa máy thật; khởi động lại làm mất dấu vết; kết luận "do con người" rồi dừng.

### 16. Bản vá và nâng cấp

1. **Chuẩn bị:** danh sách phiên bản đang chạy và ngày hết hỗ trợ từng thứ.
2. **Bắt đầu từ:** [renovatebot/renovate](../13-dev-stack-devops/README.md#ch-renovate) gom bản vá nhỏ, giới hạn số PR mở cùng lúc.
3. **Làm:** vá bảo mật trước → bản nhỏ theo lô → bản lớn từng cái một, đọc hướng dẫn chuyển → thử trên bản sao dữ liệu → mở dần. CSDL lên bản lớn thì diễn tập trọn vẹn, tính cả đường lùi.
4. **Đạt khi:** gate xanh, thời gian đáp ứng không xấu đi, không còn thứ nào quá hạn hỗ trợ.
5. **Bàn giao:** ghi điều đã đổi và cách lùi.
6. **Theo dõi:** thời gian từ lúc có bản vá nghiêm trọng tới lúc chạy thật.

**Hay hỏng:** dồn hai năm rồi nâng một lần; tự gộp mọi PR nâng cấp khi test yếu; vá mã nguồn nhưng image đang chạy vẫn là bản cũ.

### 17. Chi phí

1. **Chuẩn bị:** hóa đơn 3 tháng, chia theo dịch vụ và môi trường.
2. **Bắt đầu từ:** đặt cảnh báo ngân sách ở nhà cung cấp, rồi xem 3 khoản lớn nhất.
3. **Làm:** tắt thứ không ai dùng → hạ cỡ theo số đo → đặt hạn lưu nhật ký và backup → tắt môi trường thử ngoài giờ → cuối cùng mới cam kết dài hạn. Xem trước giá ở PR bằng [infracost/cli](https://github.com/infracost/cli) (phải đăng nhập, trong CI dùng token); repo cũ [infracost/infracost](../33-reliability-observability-operations/README.md#n2-infracost) là bản 0.10.x [đã hết vòng đời](https://github.com/infracost/infracost/blob/master/AGENTS.md). Kubernetes: [opencost/opencost](../09-engineering-checklists/README.md#operations-recovery-cost-evidence).
4. **Đạt khi:** biết giá mỗi khách hoặc mỗi đơn, và giảm chi mà không vỡ SLO.
5. **Bàn giao:** mỗi tài nguyên có nhãn chủ và mục đích.
6. **Theo dõi:** chênh lệch bất thường theo ngày, không chờ cuối tháng.

**Hay hỏng:** quên phí truyền dữ liệu ra ngoài; cắt backup để tiết kiệm; vòng lặp lỗi gọi API trả tiền cả đêm.

**Cần người quyết:** mua dịch vụ, cam kết dài hạn, xóa tài nguyên có dữ liệu.

## Nguồn và giới hạn

Docker, Let's Encrypt, OpenTofu, Google SRE, OpenTelemetry và Infracost đọc ngày 27/12/2026. Hai trang Kubernetes và một phần hướng dẫn CISA đọc qua bản trích, nên mở lại nguyên văn trước khi dựa vào. Khóa ghi state của OpenTofu chưa tra. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Công cụ dòng lệnh, editor và hệ điều hành trong hạng mục này xem ở [catalog](../catalog/software/devops.md); chi tiết: [mục 32](../32-platform-delivery-engineering/README.md), [mục 33](../33-reliability-observability-operations/README.md), [mục 36](../36-self-hosting-homelab/README.md).
