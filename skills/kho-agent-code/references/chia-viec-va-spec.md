# Chẻ việc, spec và kế hoạch

## Ba tài liệu, ba tuổi thọ

| | Sống bao lâu | Có đường dẫn tệp và chữ ký hàm? |
|---|---|---|
| Spec: hệ phải làm gì, không làm gì | Nhiều tuần | Không. Mã đổi là spec nói sai |
| Phiếu việc: một lát có thể giao | Vài ngày | Không, chỉ hành vi và cách kiểm |
| Kế hoạch thi công | Viết ngay trước khi chạy | **Có**, chính xác từng tệp |

Trộn ba thứ là lý do các bộ hướng dẫn hay cãi nhau về chuyện "có nên ghi đường dẫn hay không".

## Hỏi cho ra spec

- Agent tự tra được (thư viện đang dùng, cột nào có sẵn) thì tự tra. Chỉ hỏi điều **người phải quyết**.
- Hỏi theo lượt: gom mọi câu không phụ thuộc nhau vào một lượt, mỗi câu kèm phương án đề xuất và lý do ngắn. Câu phụ thuộc câu trước để lượt sau.
- Không ai trả lời được: ghi giả định, đánh dấu, và nói rõ hỏng gì nếu giả định sai.

Spec cần đủ: vấn đề của ai, hành vi mong đợi kèm ví dụ vào/ra, **không làm gì**, dữ liệu và quyền, cách kiểm. Rồi tự soi 5 nhóm mà spec hay im lặng: rỗng hoặc thiếu, trùng, đến cùng lúc, quá lớn, người không có quyền. Mỗi nhóm có liên quan thì thêm một ca.

## Chẻ phiếu

Chẻ **dọc**: mỗi lát đi từ đầu vào tới chỗ người dùng thấy được, chạy được một mình. Chẻ ngang (hết bảng, rồi hết API, rồi hết màn hình) thì tới cuối mới biết sai.

Cỡ vừa: nhỏ nhất mà vẫn đáng một lượt review riêng. Mỗi phiếu ghi phiếu nào phải xong trước; phiếu nào không chờ ai là làm được ngay.

Ngoại lệ: đổi máy móc trên diện rộng (đổi tên cột, đổi thư viện) thì không chẻ dọc được. Làm **mở rộng rồi thu lại**: thêm cái mới cạnh cái cũ → chuyển từng cụm nơi gọi, mỗi cụm một PR → xóa cái cũ khi `rg` không còn ai gọi.

Tách riêng: đổi cấu trúc (hành vi giữ nguyên) và đổi hành vi. Hai việc trong một diff thì không ai review được.

Việc khó dự đoán nhất làm **trước**. Chưa rõ có làm được không thì viết thử một bản vứt đi, giữ lại câu trả lời, bỏ mã.

## Kế hoạch thi công

Kế hoạch ghi các **quyết định mà người làm không tự quyết được một mình**, không chép mã vào.

```markdown
Mục tiêu: <một câu>          Spec: <đường dẫn>
Ràng buộc chung: <bản Node, không thêm thư viện, giữ API cũ…>
Soi kỹ: <nhóm đầu vào mà spec im lặng, đã thêm ca>

### Việc 2: Khóa trùng đơn
Tệp: sửa src/don/tao.ts; thêm src/don/tao.test.ts
Nhận từ việc 1: `khoaDon(khachId, ma): string`
Giao cho việc 3: `taoDon(input): Promise<{don: Don, moi: boolean}>`
Test: "gửi lại cùng mã trả đơn cũ" → `moi === false`, bảng còn đúng 1 dòng
Chạy: pnpm vitest run src/don/tao.test.ts   Mong: đỏ trước khi sửa, xanh sau
```

Dấu hiệu kế hoạch hỏng:

- "Xử lý các trường hợp biên", "TBD", "tương tự việc 1": là lỗ hổng, viết hẳn ra.
- Dài hơn đoạn mã nó mô tả: đang viết mã trong kế hoạch.
- Số liệu, thông báo lỗi, tên trường kể lại bằng lời: chép **nguyên văn** từ spec.
- Hai việc cùng sửa một tệp mà ghi là làm song song.

## Khi nào bỏ qua hết phần trên

Việc sửa trong một tệp, có cách kiểm rõ: làm luôn. Đề xuất: từ 3 tệp trở lên, hoặc chạm dữ liệu, tiền, quyền thì viết kế hoạch và cho người xem trước.
