# 10 · Kiểm thử và cổng chất lượng

**Đích:** bộ test đỏ khi sản phẩm hỏng, xanh khi sản phẩm đúng, và nhanh đến mức ai cũng muốn chạy.

Gồm các hạng mục: `quality-gate`.

> Làm một việc cụ thể: xem [kiểm thử theo 15 loại việc](10-kiem-thu-chi-tiet.md) (cổng CI, E2E, kiểm tải, so ảnh, test chập chờn).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Test bắt được lỗi | Cố ý làm hỏng mã thì có test đỏ | [stryker-mutator/stryker-js](../13-dev-stack-devops/README.md#ch-strykerjs), [boxed/mutmut](../30-software-testing-quality/README.md#n2-mutmut) trên phần quan trọng | Ngưỡng tự đặt, chỉ tăng không giảm |
| Có test thật sự chạy | "0 test" là trượt | Kiểm số test, mã thoát | [PLAYBOOK §4](../PLAYBOOK.md#4-xưởng-phần-mềm-chất-lượng-phát-hành--vận-hành) |
| Độc lập | Chạy riêng lẻ, đảo thứ tự, song song đều xanh | Chạy ngẫu nhiên thứ tự | [Playwright](https://playwright.dev/docs/best-practices) |
| Theo mắt người dùng | Tìm phần tử theo vai trò và nhãn, không theo lớp CSS | Đọc test | Như trên |
| Ổn định | Test chập chờn được sửa hoặc xóa có lý do, không chạy lại cho xanh | Đếm lần đỏ rồi xanh trên cùng commit | Đề xuất |
| Nhanh | Cổng trước commit dưới khoảng 1 phút; cổng PR dưới khoảng 10 phút | Đo CI | Đề xuất |

Độ phủ dòng chỉ cho biết chỗ nào **chưa** được chạy. 100% độ phủ vẫn có thể không kiểm điều gì.

## Làm theo thứ tự

1. **Liệt kê điều không được hỏng:** 5–10 luồng mà hỏng là mất tiền hoặc mất dữ liệu.
2. **Chọn tầng rẻ nhất bắt được lỗi:** kiểu dữ liệu và lint → test đơn vị cho logic → test tích hợp với CSDL thật → vài test E2E cho luồng chính.
3. **Tìm ca bằng câu hỏi:** rỗng, một, rất nhiều, đúng biên, vượt biên, trùng, đồng thời, sai thứ tự, múi giờ, chữ có dấu, mất mạng.
4. **Xem test đỏ trước.** Test chưa từng đỏ thì chưa biết nó kiểm gì.
5. **Quy tắc tổng quát** cho phần tính toán: khai bất biến để máy tự sinh ca, ví dụ mã hóa rồi giải mã phải ra bản gốc.
6. **Dựng cổng CI** bắt buộc trước khi gộp. Mỗi cổng có một ca cố tình sai để chứng minh nó chặn.
7. **Lỗi từ thực tế** luôn thành test mới trước khi sửa.
8. **Dọn định kỳ:** xóa test trùng, test chỉ lặp lại mã, test không ai hiểu.

### Kiểm tải

Đặt mục tiêu trước (ví dụ p95 dưới 300 ms ở 200 yêu cầu/giây). Dùng dữ liệu cỡ thật. Tăng dần tới khi gãy để biết giới hạn, và ghi cả tỷ lệ lỗi, không chỉ thời gian trung bình.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| JS/TS | [vitest-dev/vitest](../30-software-testing-quality/README.md#vitest-factory) + [mswjs/msw](../30-software-testing-quality/README.md#n2-msw) | |
| Python | [pytest-dev/pytest](../30-software-testing-quality/README.md#pytest-factory) + [HypothesisWorks/hypothesis](../30-software-testing-quality/README.md#hypothesis-factory) | |
| Trình duyệt | [microsoft/playwright](../11-browser-computer-use-sandbox/README.md#playwright) | |
| CSDL và hàng đợi thật | [testcontainers/testcontainers-python](../30-software-testing-quality/README.md#testcontainers-python-factory) | |
| API | [schemathesis/schemathesis](../30-software-testing-quality/README.md#schemathesis-factory), [oasdiff/oasdiff](../29-software-architecture-api-contracts/README.md#oasdiff-compatibility-gates) | |
| Tải | [grafana/k6](../30-software-testing-quality/README.md#k6-factory) | |
| Hình ảnh và tiếp cận | [mapbox/pixelmatch](../06-ui-ux-design/README.md#ch-pixelmatch), [dequelabs/axe-core](../06-ui-ux-design/README.md#ch-axe-core) | |
| Chạy cùng luật ở máy và CI | [pre-commit/pre-commit](../13-dev-stack-devops/README.md#ch-pre-commit) | |

## Sai hay gặp

- Giả mọi thứ, cuối cùng chỉ kiểm được cái giả.
- `sleep(3)` thay cho chờ điều kiện.
- Snapshot khổng lồ, ai cũng bấm cập nhật mà không đọc.
- Hạ ngưỡng hoặc bỏ qua test để kịp phát hành.
- Công cụ in cảnh báo nhưng thoát mã 0, nên CI vẫn xanh.

## Câu giao việc

> Viết test cho [mô-đun]. Trước hết liệt kê hành vi và ca biên, đánh dấu ca nào chưa có. Dùng CSDL thật qua container. Sau khi xanh, cố ý làm hỏng mã ở 5 chỗ khác nhau và cho tôi xem test nào bắt được chỗ nào. Không sửa mã sản phẩm nếu chưa hỏi. Không dùng `sleep`.

## Nguồn và giới hạn

Trang Playwright đọc nguyên văn ngày 27/12/2026. Các mốc thời gian là đề xuất. Chi tiết: [mục 30](../30-software-testing-quality/README.md), [mục 09](../09-engineering-checklists/README.md).
