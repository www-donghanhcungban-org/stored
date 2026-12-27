---
name: kho-data
description: "Làm dữ liệu phân tích ra số tin được: nạp, làm sạch, kiểm và đối soát, dựng mô hình bảng, nạp dần, định nghĩa chỉ số, số cho dashboard, phân tích, dự báo với SQL, dbt, Airflow, BigQuery, ClickHouse, DuckDB, pandas, Polars. Dùng khi hai báo cáo ra hai số, doanh thu bị nhân đôi, thiếu đơn đến trễ, chạy lại ra số khác, chuyển kho dữ liệu, so hai nhóm khách hoặc chi nhánh, dự báo nhu cầu, hỏi dữ liệu bằng lời. Thử nghiệm A/B, phễu, đặt sự kiện dùng kho-san-pham; hình thức dashboard dùng kho-thiet-ke-ui; CSDL giao dịch dùng kho-backend; tìm trong tài liệu dùng kho-rag. Keywords: data pipeline, ETL, dbt, incremental, data quality, reconciliation, metrics, KPI, forecasting."
---

# Dữ liệu: từ nguồn tới con số dùng để quyết định

Truy vấn chạy được không có nghĩa là số đúng. Mỗi con số phải **khớp với một nguồn độc lập** trước khi đưa cho ai.

## Chọn nhánh

| Tình huống | Làm |
|---|---|
| Nạp từ API, tệp, CSDL; nạp dần; dbt, Airflow, BigQuery, ClickHouse; chạy bù | [nạp và mô hình](references/nap-va-mo-hinh.md) |
| Bảng lạ, dữ liệu bẩn, đặt phép kiểm, hai nơi lệch số, chuyển kho | [kiểm và đối soát](references/kiem-va-doi-soat.md), `scripts/doi_soat.py` |
| Định nghĩa chỉ số, số cho dashboard, công thức giữ chân và phễu, hỏi dữ liệu bằng lời | [chỉ số và dashboard](references/chi-so-va-dashboard.md) |
| So hai nhóm có sẵn, tìm nguyên nhân, dự đoán, dự báo (thiết kế và chấm thử nghiệm A/B: kho-san-pham) | [phân tích và dự báo](references/phan-tich-va-du-bao.md), `scripts/so_du_bao.py` |

"Vì sao số này sai" đi theo thứ tự: định nghĩa → độ tươi → hạt và phép nối → bộ lọc, múi giờ → công thức. Dừng ở chỗ sai đầu tiên.

## Quy trình

1. **Chốt con số cần ra.** Vẽ tay bảng kết quả với cột thật và vài dòng giả, viết thẻ chỉ số (công thức, tính vào ngày nào, loại trừ gì, múi giờ), rồi đi ngược về nguồn.
   Xong khi: mỗi cột đầu ra chỉ được về một cột nguồn, và người dùng nhận thẻ chỉ số.
2. **Khám nguồn.** Với mỗi bảng: một dòng là một gì, khóa có trùng hay rỗng không, tỷ lệ rỗng theo tháng, có xóa mềm hay dữ liệu thử không.
   Xong khi: có con số cho từng câu, chạy trên toàn bảng chứ không trên 1.000 dòng đầu.
3. **Tìm một số neo**: một tổng đã được người khác tin, như sổ kế toán, báo cáo cổng thanh toán, hoặc 20 dòng tính tay.
   Xong khi: có số neo kèm khoảng ngày và cách nó được tính.
4. **Dựng bản đơn giản nhất**: nạp toàn bộ, ba tầng thô → sạch → dùng, viết quan hệ mong đợi trước mỗi phép nối và đếm dòng trước, sau.
   Xong khi: bảng dùng có khóa duy nhất đã kiểm, và tổng khớp số neo hoặc giải thích được từng phần lệch.
5. **Chặn cái sai đi tiếp.** Ghi ra bảng tạm, kiểm, đạt mới thay bảng đang dùng; hỏng thì giữ số cũ và báo.
   Xong khi: cố ý làm hỏng nguồn (nhân đôi một ngày, xóa một ngày) thì bảng đang dùng không đổi.
6. **Chỉ nạp dần khi nạp toàn bộ quá chậm.** Lọc theo cột sửa cuối của nguồn, có đoạn lùi, gộp theo khóa, nhận khoảng ngày làm tham số.
   Xong khi: chạy hai lần không đổi số; bản nạp dần khớp bản dựng lại từ đầu qua `scripts/doi_soat.py`.
7. **Thử phá kết luận của mình** trước khi báo: tính theo đường thứ hai, chia nhóm nhỏ, tìm lời giải thích khác.
   Xong khi: báo cáo có số chính, khoảng không chắc, dữ liệu tới ngày nào, và điều chưa biết.

## Bẫy

- Nối đơn hàng với món hàng rồi cộng cột của đơn: phí ship, giảm giá nhân theo số món. Gộp món trước khi nối. `DISTINCT` không chữa được, nó còn xóa nhầm hai món giống nhau.
- Cộng người dùng duy nhất từng ngày ra tháng, hoặc lấy trung bình của tỷ lệ. Bảng gộp chỉ được giữ tử, mẫu và bản phác, không giữ kết quả đã chia hay đã đếm.
- Nạp dần lọc theo ngày tạo: đơn cũ được hoàn tiền hôm nay không bao giờ cập nhật. Lọc theo cột sửa cuối, dùng `>=`, và có đoạn lùi.
- `NOT IN` với danh sách có `NULL` trả 0 dòng, đọc như "không có lỗi nào". Dùng `NOT EXISTS`.
- pandas `merge` cho khóa rỗng khớp nhau và nhân dòng; Polars, SQL thì không. Chuyển từ thư viện này sang thư viện kia đổi kết quả mà không báo.
- Thay thiếu bằng 0 vì kho cột khuyên tránh `Nullable`: tuổi, giá, điểm bị kéo trung bình xuống. Cột đo thì giữ `NULL`; mặc định 0 chỉ cho bộ đếm.
- Tổng hai bên khớp nên kết luận chuyển kho xong. Lỗi bù trừ chỉ lộ khi so từng dòng theo khóa. Mã, số điện thoại, mã số thuế so nguyên văn (`--cot-chu`): quy về số thì `0912` bằng `912`.
- Hai tệp rỗng, hoặc chỉ so khóa, cũng ra "khớp". Đọc số dòng và danh sách cột đã so trước khi tin.
- Cắt ngày theo UTC: đơn từ 0 giờ tới 7 giờ sáng Việt Nam rơi sang ngày hôm trước. Đổi múi giờ **trước** khi cắt ngày.
- Tính độ tin cậy trên số dòng trong khi chia nhóm theo người. 10.000 lượt của 200 người là 200 quan sát.
- Báo MAE mới thấp hơn trong khi bản mới bỏ mất các điểm khó. Chỉ so trên điểm chung, và luôn so với mốc "cùng thứ tuần trước".
- `dbt run --select` gõ sai tên vẫn báo thành công vì không chạy gì. Đọc số mô hình đã chạy.
- Sửa phép kiểm cho xanh vì sắp họp. Phép kiểm đỏ là manh mối; báo số cũ kèm lời nói rõ còn hơn số mới sai.

## Kiểm trước khi báo xong

- [ ] Tổng khớp số neo; phần lệch được giải thích bằng tiền, không bằng "chênh nhẹ".
- [ ] Khóa của mỗi bảng dùng duy nhất và không rỗng; số dòng trước và sau mỗi phép nối đúng quan hệ đã viết.
- [ ] Chạy lại hôm nay và chạy lại một ngày tháng trước đều ra đúng số cũ.
- [ ] Mỗi con số có định nghĩa, khoảng ngày, múi giờ và "dữ liệu tới lúc".
- [ ] So nhóm có khoảng tin cậy và đơn vị quan sát đúng; dự báo có so mốc và tỷ lệ phủ thật của khoảng.
- [ ] Truy vấn trên kho tính tiền đã xem trước lượng quét; không in dữ liệu cá nhân ra nhật ký.

## Cần người quyết

Định nghĩa chỉ số gắn với tiền, thưởng, báo cáo ra ngoài; sửa số của kỳ đã chốt; xóa hoặc dựng lại toàn bộ bảng lớn; chạy bù tốn nhiều tiền; dùng dự đoán cho tín dụng, tuyển dụng, y tế; đưa dữ liệu cá nhân sang nơi mới.

## Giao lại

Con số và câu kết luận; thẻ chỉ số; bảng đối soát với số neo; lệnh chạy lại theo khoảng ngày; phép kiểm nào chặn, phép nào chỉ báo và báo cho ai; dữ liệu đã loại và số dòng; điều chưa chắc.

Nguồn đã tổng hợp và giấy phép: [references/nguon.md](references/nguon.md).
