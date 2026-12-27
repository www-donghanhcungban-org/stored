# Test chập chờn và cổng CI

## Mục lục

- [Đo trước](#đo-trước)
- [Tìm nguyên nhân](#tìm-nguyên-nhân)
- [Sửa hoặc cách ly](#sửa-hoặc-cách-ly)
- [Chỉ đỏ ở CI](#chỉ-đỏ-ở-ci)
- [Cổng CI không xanh giả](#cổng-ci-không-xanh-giả)
- [CI chậm](#ci-chậm)

## Đo trước

Chập chờn là cùng commit, cùng test, kết quả khác nhau. Đếm từ báo cáo JUnit của nhiều lần chạy:

```bash
python3 scripts/chap_chon.py junit ket-qua/lan-*.xml
python3 scripts/chap_chon.py so-lan --ty-le 0.05
```

Lệnh thứ hai trả số lần xanh liên tiếp cần có để tin (95%) rằng tỷ lệ hỏng đã xuống dưới mức nêu ra. Số lần xanh mà lệnh thứ nhất gợi ý tính từ tỷ lệ đo được, sàn 10 lần (đề xuất): đo càng ít lần thì tỷ lệ đó càng lệch, nên coi là mức tối thiểu.

- Playwright **mặc định giấu** lần đỏ đã chạy lại thành xanh khỏi báo cáo JUnit, nên lệnh `junit` sẽ nói "chưa thấy chập chờn". Khi đo thì chạy với `--retries=0`; muốn giữ chạy lại thì bật `['junit', { outputFile: 'kq.xml', includeRetries: true }]` (từ Playwright 1.59, hoặc biến `PLAYWRIGHT_JUNIT_INCLUDE_RETRIES=1`).
- Chạy nhiều trình duyệt: đỏ ở Firefox mà xanh ở Chromium là lỗi riêng của Firefox, không phải chập chờn. Script tách được khi các project nằm chung một tệp. Mỗi project một tệp thì bật `includeProjectInTestName: true`, hoặc đo riêng từng project.

| Xanh liên tiếp | Tỷ lệ hỏng thật vẫn có thể tới |
|---|---|
| 10 | 26% |
| 20 | 14% |
| 59 | 5% |
| 299 | 1% |

Vì sao mức nhỏ vẫn đau: 300 test, mỗi test hỏng oan 0,1% số lần, thì cả bộ đỏ oan khoảng 26% số lần chạy.

Test cũ hỏng 1 trong 30 lần mà sửa xong chạy 10 lần xanh thì **chưa biết gì**. Tái hiện ở điều kiện khắc nghiệt để nâng tỷ lệ hỏng lên trước, sửa, rồi chạy lại đúng điều kiện đó.

## Tìm nguyên nhân

Mỗi phép thử loại một nhóm. Làm theo thứ tự:

| Thử | Đỏ thì nghi |
|---|---|
| Chạy một mình test đó, lặp (`--repeat-each=100 --workers=1`) | Chờ sai, đồng hồ, ngẫu nhiên trong chính test |
| Một mình thì xanh, chạy cả tệp thì đỏ | Test trước để lại trạng thái |
| `--workers=1` xanh, nhiều worker đỏ | Dữ liệu, tài khoản, cổng, tệp dùng chung |
| Đảo thứ tự ngẫu nhiên | Phụ thuộc thứ tự |
| Bóp CPU, giới hạn bộ nhớ | Chờ theo thời gian |
| Đổi `TZ`, chạy lúc gần nửa đêm hoặc cuối tháng bằng đồng hồ giả | Ngày giờ |
| Cắt mạng ra ngoài | Có gọi dịch vụ thật |

Tìm test gây bẩn: chia đôi danh sách các test chạy trước nó, giữ nửa còn làm nó đỏ.

Trước khi kết luận "test dở", hỏi: **người dùng có gặp đúng chuyện này không?** Bấm nhanh trước khi trang sẵn sàng, hai yêu cầu cùng lúc, thử lại sau khi mạng rớt đều là lỗi sản phẩm mà test vô tình bắt được. Khi đó sửa mã.

## Sửa hoặc cách ly

- Sửa gốc: chờ điều kiện thay cho chờ giờ, dữ liệu riêng cho mỗi worker, đồng hồ truyền vào, dọn trong fixture để chạy cả khi test đỏ.
- **Không tính là sửa:** tăng thời gian chờ chung, thêm lần chạy lại, `sleep`, `skip` ở CI.
- Chưa sửa kịp: chuyển sang nhóm cách ly **vẫn chạy** nhưng không chặn, kèm chủ, liên kết việc, ngày hết hạn. Đề xuất 14 ngày, tối đa 5 test. Hết hạn mà chưa sửa thì đỏ, buộc quyết định: sửa hay bỏ có duyệt.
- Test của luồng tiền và quyền không được cách ly khi chưa có kiểm thay thế.

## Chỉ đỏ ở CI

1. Tải vết và log, so phiên bản: ngôn ngữ, trình duyệt, ảnh container, tệp khóa thư viện.
2. Tệp bị git bỏ qua (`.env`, dữ liệu mẫu, mã sinh ra) có ở máy mà không có ở CI. Thử bằng bản clone mới trong thư mục trống.
3. Khác chữ hoa chữ thường của tên tệp: macOS cho qua, Linux không.
4. Chạy lại đúng số worker và CPU của CI.
5. Bộ nhớ đệm hỏng: chạy một lần không có đệm trước khi đổi mã.

## Cổng CI không xanh giả

- **Có ca cố ý sai** cho mỗi cổng, thử một lần ở nhánh tạm: lint sai, kiểu sai, test đỏ. Cổng chưa từng thấy đỏ là cổng chưa kiểm.
- Không test nào được tìm thấy phải đỏ. pytest trả mã 5; Jest và Vitest có cờ cho qua khi không có test, đừng bật. Ghi số test tối thiểu vào cổng nếu công cụ không tự báo.
- GitHub Actions: `run:` không ghi `shell: bash` thì không có `pipefail`, nên `npm test | tee log` luôn đạt nếu `tee` đạt. Ghi `shell: bash`.
- Job bị bỏ qua vì `if:` được tính là đạt với kiểm tra bắt buộc. Workflow bị bỏ qua vì lọc `paths` thì ngược lại, treo mãi ở trạng thái chờ. Dùng một job gộp làm điều kiện duy nhất:

```yaml
  cong:
    if: always()
    needs: [lint, test, e2e]
    runs-on: ubuntu-latest
    steps:
      - shell: bash
        env:
          KQ: ${{ join(needs.*.result, ' ') }}
        run: |
          for k in $KQ; do
            [ "$k" = "success" ] || { echo "có job: $k"; exit 1; }
          done
```

Job được phép bỏ qua thì liệt kê tên riêng, đừng cho `skipped` qua hàng loạt.

- `continue-on-error`, `|| true`, `--passWithNoTests`, `test.only` còn sót: tìm trong repo khi rà cổng.
- Công cụ quét lỗi hay hết giờ phải đỏ, không ghi "0 phát hiện".
- Cổng chạy trên bản gộp với nhánh chính, không chỉ trên nhánh của PR.
- Đặt `timeout-minutes` cho mọi job. Mặc định của GitHub là 6 giờ.

## CI chậm

Đo đường dài nhất trước, đừng tối ưu job không nằm trên nó.

1. Lint và kiểm kiểu chạy song song với test, không xếp trước nếu test không cần kết quả của chúng.
2. Đệm thư viện theo tệp khóa. Đệm mất hơn thời gian tiết kiệm được thì bỏ.
3. Hủy lần chạy cũ của cùng PR (`concurrency` với `cancel-in-progress`), nhưng không hủy ở nhánh chính.
4. Chia mảnh theo **thời gian** test, không theo số tệp.
5. Lấy mã nông thay cho `fetch-depth: 0` nếu job không cần lịch sử.
6. Chỉ chạy phần bị ảnh hưởng ở PR thì phải chạy đủ ở nhánh chính.

Mốc đề xuất: phản hồi đầu dưới 3 phút, toàn bộ dưới 10 phút.
