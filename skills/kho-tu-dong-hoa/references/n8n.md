# n8n

Phần lớn theo bộ skill của czlonkowski, tác giả thử trên bản 2.38 và 3.x. Tên tham số đổi theo phiên bản: xem bản đang chạy bằng `n8n --version` trước.

## Rà một luồng có sẵn

```bash
python3 scripts/soi_n8n.py luong.json
```

Rồi đọc tay phần script không thấy: dữ liệu có đúng nghĩa không, gửi trùng thì sao, ai xem hàng chờ.

Tệp đưa vào git gồm cả **nút đã tắt** và **dữ liệu ghim** (`pinData`): khóa cũ và thông tin khách hay nằm ở đó. Gỡ dữ liệu ghim trước khi xuất. Script chỉ nhận ra khóa có dạng quen; khóa là chuỗi trơn thì tự tìm ở tiêu đề và tham số.

## Lỗi

Ba lớp, thiếu lớp nào cũng có thứ lọt:

1. **Thử lại ở nút:** `retryOnFail`, tối đa 5 lần, cách nhau tối đa 5 giây. Nó thử lại **mọi** loại lỗi, không lọc theo mã. Nghẽn dài hơn vài chục giây thì phải hẹn lại cả mục, không trông vào đây.
2. **Nhánh lỗi của nút** cần đủ hai việc: `onError: "continueErrorOutput"` **và** nối đầu ra lỗi. Đầu ra lỗi nằm sau các đầu ra thường: `main[1]` ở nút một đầu ra, `main[2]` ở `IF`.
3. **Luồng xử lý lỗi chung** bắt đầu bằng `Error Trigger`, phải **gán** trong cài đặt của từng luồng. Dựng xong mà không gán thì vô dụng. Nó báo qua kênh **khác** kênh luồng chính dùng: Slack chết thì cả hai cùng im.

Nhánh lỗi nối vào nút rỗng coi như đã xử lý, nên luồng lỗi chung không chạy. Không định làm gì với lỗi thì trả `onError` về mặc định `stopWorkflow`, để lần chạy đỏ và luồng lỗi chung chạy. Chỉ gỡ dây mà giữ `continueErrorOutput` là mất mục mà vẫn xanh.

Nhánh lỗi **không** bắt được:

- Lỗi trong `{{ }}`: trường thành `null`, mục vẫn đi đường thành công. Nút `IF` hay `Filter` có biểu thức hỏng thì mọi mục rơi về nhánh sai.
- Nút Code bằng Python bị chặn trước khi chạy: mục **chưa xử lý** đi ra đường thành công.

Nên sau bước biến đổi quan trọng, thêm phép kiểm trường có giá trị.

## Mất dữ liệu im lặng

| Nút | Chuyện xảy ra | Sửa |
|---|---|---|
| `Switch` | Mục không khớp luật nào bị bỏ | `options.fallbackOutput: "extra"` và nối tới hàng chờ |
| `Merge` | Nối 3 nguồn, chỉ nhận 2 | `numberInputs: 3` ở kiểu nối tiếp, chọn nhánh, SQL, `combineByPosition` (sai tên tham số thì bị bỏ qua, không báo). `combineByFields` và `combineAll` luôn chỉ nhận 2: nối hai nút Merge liên tiếp |
| `Merge` chọn nhánh | `useDataOfInput` đếm từ 1, dây nối đếm từ 0 | Nguồn số N nằm ở `main[N-1]` |
| CSDL trả 0 dòng | Nút sau không chạy, luồng dừng xanh | `alwaysOutputData: true` rồi rẽ nhánh |
| `Date & Time` | Các trường khác của mục biến mất | `options.includeInputFields: true` |
| Sau khi các nhánh gặp nhau | `$json` là của nhánh vừa chạy | Gọi theo tên nút: `$('Nhận đơn').item.json.ma` |
| Lấy danh sách | Mặc định chỉ một trang | Bật lấy tất cả, hoặc phân trang có sẵn của `HTTP Request` |

## Webhook

- Dữ liệu gửi tới nằm trong `$json.body`, không ở gốc.
- Bật xác thực. Đừng so khóa trong nút `IF`, vì khóa nằm lộ trong tệp luồng.
- Chữ ký phải tính trên **thân gốc**: `options.rawBody: true` rồi nút `Crypto` HMAC. Ghép lại từ `$json.body` ra chuỗi khác. Stripe ký `thời điểm.thân`, không chỉ thân.
- Trả lời nhanh (nhận xong là 200), làm sau. Bên gửi chờ lâu sẽ gửi lại.
- Kiểu trả lời bằng nút riêng: **mọi** nhánh phải tới một nút trả lời; mã nằm ở `options.responseCode`, mặc định 200 kể cả trên nhánh lỗi, còn viết ở ngoài `options` thì bị bỏ qua.

## Chống trùng và ghi

- Không có giao dịch xuyên nút. Các câu phải cùng thành bại thì đặt trong **một** nút, `options.queryBatching: "transaction"`.
- Câu SQL dùng `$1` với `options.queryReplacement`. `{{ }}` trong câu được thay thành chữ trước khi tới CSDL, là lỗ tiêm lệnh. Truyền tham số bằng **một biểu thức trả về mảng**: `={{ [$json.ma, $json.dia_chi] }}`. Dạng chuỗi `={{ a }},={{ b }}` ở nút Postgres bản 2.5–2.7 bị tách tiếp theo dấu phẩy **trong giá trị** (địa chỉ, `1,5`) nên lệch vị trí. Nâng n8n không tự nâng bản của nút đã có: xem `typeVersion` trong tệp.
- Nút MySQL từ bản 2.3 đổi tham số toàn chữ số thành số khi chạy câu SQL: `0101234567` ghi vào cột chữ thành `101234567`. Với mã số thuế, số điện thoại thì bọc `LPAD($1, 10, '0')` và đọc lại một dòng để thử.
- `Remove Duplicates` nhớ qua các lần chạy (bản 2) tiện để lọc nguồn. Nó nhớ **lúc mục đi qua**, nên đặt trước bước dễ hỏng là mất mục khi hỏng. Việc quan trọng thì dùng bảng riêng: mã duy nhất, trạng thái `đang làm / xong / hỏng`, đổi thành `xong` ở cuối.
- `$getWorkflowStaticData` không phải nơi giữ dữ liệu cần tin: chạy tay không lưu, hai lần chạy ghi đè nhau.

## Tách luồng

- Nhánh song song trên màn hình vẫn chạy **lần lượt**. Song song thật: gọi luồng con với `mode: each` và `waitForSubWorkflow: false`; khi đó không biết con nào xong, phải ghi vào bảng.
- Luồng con khai đầu vào có kiểu. Đổi tên một trường thì bên gọi cũ không báo lỗi, bên trong nhận `undefined`: sửa mọi bên gọi cùng lúc.
- Luồng con thân chỉ xử lý một mục thì gọi `mode: each`. Mặc định `all` đưa cả lô vào một lần.
- Nên tách khi quá khoảng 15 nút biến đổi.

## Tự chạy

- **`N8N_ENCRYPTION_KEY`** đặt trước lần chạy đầu và cất ngoài máy. Mất nó thì bản backup CSDL không mở được credential nào. Sửa giá trị này không phải là xoay khóa.
- Backup CSDL **trước** khi nâng cấp. Phần đổi schema chỉ đi một chiều: lùi image mà không khôi phục CSDL thì hỏng. Từ 2 lên 3, chạy báo cáo chuyển đổi khi còn ở bản 2.
- Ghim phiên bản; `n8n`, các máy làm việc và `runners` cùng đúng một bản.
- Chế độ hàng đợi: biến môi trường của máy chính và máy làm việc phải giống nhau trừ địa chỉ công khai. Lệch thì màn hình hiện đúng mà chạy thì lỗi. Tệp nhị phân không để ở ổ đĩa riêng của từng máy.
- `EXECUTIONS_DATA_MAX_AGE` và `EXECUTIONS_DATA_PRUNE_MAX_COUNT`: cái nào tới trước thì cắt. 10.000 lần chạy mỗi ngày với trần 20.000 chỉ còn hai ngày lịch sử.
- Dữ liệu lần chạy chứa thông tin khách: đặt hạn xóa. `/metrics` không có mật khẩu.
- Ai tới trang cài đặt đầu tiên là chủ: tạo tài khoản trước khi đưa địa chỉ cho người khác.
- Nút cộng đồng là mã lạ chạy cùng khóa của mình; đọc trước khi bật.
