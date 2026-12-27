# Khám bảng, kiểm và đối soát

## Khám một bảng lạ, theo thứ tự

1. **Hạt.** Đoán câu "một dòng là một …" rồi thử bác bỏ:

   ```sql
   select count(*) as dong,
          count(distinct ma_don) as khoa,
          sum(case when ma_don is null then 1 else 0 end) as khoa_rong
   from don_hang;
   ```

   `dong > khoa` thì lấy hai dòng cùng khóa ra xem khác nhau ở cột nào: đó là phần còn thiếu của khóa.
2. **Tên cột không phải nghĩa.** `status`, `amount`, `created_at` phải xem giá trị thật: `amount` gồm thuế chưa, đơn vị gì, âm nghĩa là hoàn hay sai.
3. **Rỗng.** Tỷ lệ rỗng từng cột, chia theo tháng. Rỗng bắt đầu từ một ngày là do đổi phần mềm, không phải do khách.
4. **Mồ côi.** Đếm khóa ngoại không có cha trên **toàn bảng**; làm trên mẫu lấy riêng hai bảng thì gần như dòng nào cũng thành mồ côi.
5. **Xóa mềm và dữ liệu thử.** Tìm `is_deleted`, `deleted_at`, tài khoản nội bộ, email thử, đơn 1.000 đ.
6. **Thời gian.** Cột là UTC hay giờ địa phương; dòng cuối cùng là lúc nào; có ngày nào trống.

Ghi lại phần **đã xem tới đâu** (khoảng ngày, số dòng). Kết luận từ 1.000 dòng đầu không nói về cả bảng.

## Bốn thứ khác nhau đừng gộp

Chưa biết · không áp dụng · bằng 0 thật · đọc lỗi. Gộp chúng thành `0` làm sai trung bình; gọi `dropna()` làm mất dòng mà không ai biết. Số bị thiếu thì giữ `NULL`; cần điền thì thêm cột ghi "đã điền".

- CSV không phân biệt rỗng và chuỗi trống. Oracle coi hai thứ là một. Chuyển kho dữ liệu là chỗ hay lộ ra.
- pandas `merge` cho hai khóa rỗng **khớp nhau**, nên hai bên mỗi bên 1.000 dòng rỗng thành 1.000.000 dòng. Polars và SQL thì không khớp.
- Polars tách `null` và `NaN`: `fill_null` không đụng tới `NaN`. Sau khi chuyển từ pandas, dùng `fill_nan(None)` cho cột số thực.
- `NOT IN (select …)` mà danh sách có một `NULL` thì trả **0 dòng**. Dùng `NOT EXISTS`, hoặc lọc `IS NOT NULL` trong truy vấn con.

## Nối bảng không nhân dòng

Trước mỗi phép nối, viết quan hệ mong đợi (1-1, n-1, n-n) rồi cho máy giữ: pandas `merge(…, validate="m:1")`, Polars `join(…, validate="m:1")`. Trong SQL so `count(*)` trước và sau. Cần gộp chi tiết thì gộp **trước khi nối**:

```sql
-- Sai: đơn 3 món thì phí ship cộng 3 lần
select sum(o.phi_ship), sum(i.tien) from don o join mon i using (ma_don);
-- Đúng
with m as (select ma_don, sum(tien) as tien_mon from mon group by ma_don)
select sum(o.phi_ship), sum(m.tien_mon) from don o left join m using (ma_don);
```

`SELECT DISTINCT` để "hết trùng" là che lỗi: hai món cùng giá trong một đơn cũng bị bỏ. `LEFT JOIN` rồi lọc cột bảng phải ở `WHERE` thì thành `INNER JOIN`.

## Chọn phép kiểm

| Tầng | Kiểm | Khi hỏng |
|---|---|---|
| Bắt buộc | Khóa duy nhất và không rỗng của mọi bảng dùng; quan hệ khóa ngoại; độ tươi của nguồn | Chặn, giữ số cũ |
| Bắt buộc với tiền | Tổng theo ngày khớp hệ thống gốc | Chặn |
| Nên có | Giá trị cho phép (lấy từ dữ liệu thật, không đoán); số dòng so với cùng thứ tuần trước | Báo |
| Chọn lọc | Một bất biến nối nhiều cột, ví dụ tổng = tiền hàng + thuế + ship | Tùy |
| Tránh | `not_null` cho mọi cột; mười biểu thức cho một bảng | |

- Kiểm ở nơi **đổi hạt** (sau nối, sau gộp), không lặp cùng phép kiểm ở mọi tầng.
- Bảng lớn: giới hạn phép kiểm trong 7 ngày gần nhất bằng `where`, chạy đủ mỗi tuần.
- Kiểm trước khi thay bảng đang dùng: ghi ra bảng tạm, kiểm, rồi mới đổi. Kiểm sau khi đã thay thì báo cáo đã sai rồi.
- Ghi vào mô tả mỗi phép kiểm khó: hỏng thì xem gì trước.
- Phép kiểm đỏ là manh mối. Không sửa phép kiểm cho xanh khi chưa giải thích được vì sao đỏ.

## Đối soát hai nơi

Ba lớp, mỗi lớp bắt thứ lớp kia bỏ sót (Google):

1. **Cấu trúc:** đủ cột, kiểu không hẹp hơn.
2. **Tổng hợp trên 100% dòng, chia theo ngày:** số dòng, số giá trị khác rỗng, tổng, nhỏ nhất, lớn nhất, tổng độ dài chữ. Không thấy lỗi bù trừ (+5 và −5).
3. **Từng dòng theo khóa** trên một phần hoặc tất cả. Thấy lỗi bù trừ, nhưng chỉ trong phần đã so.

```bash
python3 scripts/doi_soat.py nguon.csv dich.csv --khoa ma_don --cot tien,thue --cot-chu dien_thoai,ma_so_thue --lat ngay
```

Script báo khóa trùng, khóa thiếu và thừa, dòng lệch, trường hợp **tổng khớp mà dòng lệch**, và ngày nào lệch nhiều nhất. Nó đọc cả tệp vào bộ nhớ; tập lớn thì xuất một khoảng ngày.

- `--cot` so số theo giá trị (10 bằng 10.00). `--cot-chu` so nguyên văn: dùng cho mọi cột mã, kể cả mã phiên bản kiểu `1.10`.
- Dấu chấm luôn được đọc là dấu thập phân. Bên nguồn viết `1.500` theo kiểu Việt Nam (một nghìn rưỡi) mà đích là `1.5` thì vẫn ra khớp, chỉ kèm dòng `CHÚ Ý`: dừng lại xem định dạng nguồn trước khi tin.
- Số viết dạng mũ (`1e-05`) không tự quy đổi. Xuất lại dạng thập phân thường.
- Mã thoát 2 là chưa so được: tệp rỗng, thiếu cột, dòng có số ô khác tiêu đề. Hay gặp nhất là `10,5` không bọc nháy bị cắt làm hai ô; xuất lại với dấu chấm thập phân, đừng xóa dòng.
- `KHỚP KHÓA` nghĩa là chưa so giá trị cột nào.

### Đọc dấu vết

| Thấy | Thường là |
|---|---|
| Lệch dồn vào vài ngày | Lần nạp ngày đó hỏng. Tra vài khóa ở cả hai bên trước khi nạp lại |
| Lệch rải đều | Lỗi chuyển đổi có hệ thống |
| Giờ lệch cùng một số, ví dụ 7 giờ | Múi giờ |
| Số dòng bằng nhau, `count(cot)` khác | Rỗng và chuỗi trống |
| "khác số 0 đầu" | Một bên đã khai cột mã kiểu số. Nạp lại từ bản thô với kiểu chữ; đừng tự thêm số 0 |
| Tổng độ dài chữ lệch, số dòng bằng | Bị cắt hoặc thêm dấu cách |
| Số lệch 0,00000001 | Số thực và số thập phân. Tiền thì đổi kiểu, đừng đặt dung sai |
| Rất nhiều "thiếu" lẫn "thừa", số dòng bằng | Chọn sai khóa so, hoặc khóa đổi dạng khi xuất (`1` thành `1.0`, mất số 0 đầu) |
| Lệch lớn, không đều | Sai công thức; sửa phép chuyển, không nới dung sai |
| Nhỏ nhất, lớn nhất khác | Biên ngày hoặc bị cắt |

Dung sai chỉ dành cho khác **cách ghi**, không dành cho khác giá trị. Bản so mẫu đạt không thay được bản so tổng.
