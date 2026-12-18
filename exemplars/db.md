<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Cơ sở dữ liệu và migration (5 mẫu)

Mẫu công cụ schema, migration, truy vấn có kiểu và quy ước làm việc với CSDL. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Drizzle ORM: schema-as-code và suy luận kiểu từ builder (10/10)

**Là khuôn chuẩn cho:** Khuôn khai báo bảng bằng TypeScript sao cho kiểu select/insert tự suy ra từ chuỗi builder, không cần sinh mã.

[liên kết](https://github.com/drizzle-team/drizzle-orm/blob/3bcb6a27ec1f4f1602aeeb0af2f5aec61010d72d/drizzle-orm/src/column-builder.ts) · `drizzle-team/drizzle-orm` · license: Apache-2.0 (LICENSE đọc thật, nguyên văn Apache License 2.0) · ★ 36.579 (2026-12-18) · đọc mã tại `3bcb6a27`

**Vì sao hay:**

- column-builder.ts (416 dòng) mã hóa trạng thái cột vào kiểu: các tiện ích NotNull/HasDefault/IsPrimaryKey/HasRuntimeDefault là phép giao với `_: {...}`; MakeColumnConfig đổi thành cờ literal (`notNull: T extends { notNull: true } ? true : false`).
- `$type<T>()` cho phép thu hẹp kiểu dữ liệu cột (ví dụ ID có nhãn); MakeColumnConfig ưu tiên nó: `TData = T extends { $type: infer U } ? U : T['data']`.
- table.ts khai báo `$inferSelect` và `$inferInsert` trên bảng, và đánh dấu InferModel cũ là deprecated, trỏ sang hai thuộc tính này: một đường suy luận duy nhất.
- pg-core/columns/text.ts (67 dòng) là khuôn một cột: Builder + Column + overload hàm `text()`; mọi cột khác lặp đúng cấu trúc, có `entityKind` làm nhãn runtime.

**Học được:**

- Tách builder (cấu hình, chỉ kiểu) khỏi column (đối tượng runtime gắn với bảng qua `build(table)`).
- Mã hóa ràng buộc schema thành cờ ở mức kiểu để insert-type (cột bắt buộc) khác select-type.
- Một nguồn sự thật: bảng là mã, kiểu dẫn xuất từ bảng, không viết tay DTO song song.
- Overload hàm tạo cột để tên là tham số tùy chọn và enum giữ kiểu literal.

**Cách áp dụng:** Đọc column-builder.ts rồi table.ts (phần Infer\*), cuối cùng pg-core/columns/text.ts làm khuôn một cột. Bắt chước khi thiết kế DSL schema/cấu hình TypeScript cần kiểu dẫn xuất từ khai báo.

**Tránh/giới hạn:** Kiểu điều kiện lồng sâu làm lỗi biên dịch khó đọc và chậm trình biên dịch; chưa đọc phần sinh migration (drizzle-kit) nên không đánh giá được. Không sao chép tên thương hiệu Drizzle.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `drizzle-orm/src/column-builder.ts`, `drizzle-orm/src/table.ts`, `drizzle-orm/src/pg-core/columns/text.ts`, `drizzle-orm/src/pg-core/table.ts`.

## golang-migrate: giao ước Driver + bộ test dùng chung (9/10)

**Là khuôn chuẩn cho:** Khuôn định nghĩa interface driver CSDL kèm một bộ test chung mà mọi driver phải qua, và quy ước tên file migration up/down.

[liên kết](https://github.com/golang-migrate/migrate/blob/a746b101346e08a053e579a1a9259b79ecd8a9fd/database/driver.go) · `golang-migrate/migrate` · license: MIT (LICENSE: bản gốc 2016 Matthias Kadenbach, bản sửa 2018 Dale Hui; GitHub API ghi NOASSERTION do dòng đầu nhiều tên) · ★ 19.174 (2026-12-18) · đọc mã tại `a746b101`

**Vì sao hay:**

- database/driver.go ghi sẵn 7 bước viết driver mới và quy định Lock/Unlock, SetVersion trước và sau mỗi Run, Version trả -1 khi chưa có migration nào (hằng NilVersion).
- database/testing/testing.go chạy cùng một chuỗi kiểm cho mọi driver: TestNilVersion, TestLockAndUnlock, TestRun, TestSetVersion, TestDrop (Drop để cuối vì làm hỏng driver).
- TestLockAndUnlock có watchdog 15 giây để phát hiện deadlock và thử khoá lần hai phải lỗi.
- MIGRATIONS.md định nghĩa tên file {version}\_{title}.up/.down.{extension}, version là số nguyên 64 bit tăng dần, và khuyên file rỗng thì ghi một dòng comment thay vì file 0 byte.

**Học được:**

- Đặt interface nhỏ và đăng ký driver qua Register trong init(), báo lỗi khi trùng tên.
- Viết bộ test hành vi dùng chung trong package riêng để giữ nó là phụ thuộc test, rồi mọi bản cài đặt gọi lại.
- Khoá khi migrate để chỉ một tiến trình chạy, trạng thái dirty để biết migration dở dang.
- Tên file migration mã hoá thứ tự và chiều chạy; mỗi migration gồm một cặp up/down.

**Cách áp dụng:** Đọc database/driver.go rồi database/testing/testing.go. Bắt chước khi thiết kế lớp cắm thêm (nhiều CSDL, nhiều nguồn) cần một giao ước và test chung; đọc MIGRATIONS.md để chọn cách đặt tên migration.

**Tránh/giới hạn:** Chỉ đọc code, chưa chạy test. Giao ước hợp CSDL quan hệ; CSDL không có transaction DDL cần cân nhắc thêm. README còn nhắc các driver là cộng đồng, chất lượng không đều. Không đọc license tầng dưới của từng driver bên thứ ba.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `MIGRATIONS.md`, `database/driver.go`, `database/testing/testing.go`.

## sqlc: test golden-file theo thư mục testdata (9/10)

**Là khuôn chuẩn cho:** Khuôn kiểm thử trình sinh mã: mỗi ca là một thư mục gồm schema.sql, query.sql, sqlc.json và mã sinh ra được so sánh từng file.

[liên kết](https://github.com/sqlc-dev/sqlc/blob/2f3020603c46f727de05b307e148e4b2e40e7d1a/internal/endtoend/endtoend_test.go) · `sqlc-dev/sqlc` · license: MIT (LICENSE: Copyright 2024 Riza, Inc.) · ★ 18.623 (2026-12-18) · đọc mã tại `2f302060`

Hồ sơ đầy đủ trong kho: [sqlc](../34-backend-data-identity-integration/README.md#sqlc).

**Vì sao hay:**

- internal/endtoend/testdata có 416 thư mục ca (đếm bằng git ls-tree); riêng insert\_select có 4 biến thể mysql, postgresql (pgx v4, v5, stdlib), sqlite.
- Một ca nhỏ: query.sql chỉ 4 dòng, sqlc.json chọn engine postgresql và sql\_package pgx/v5, go/query.sql.go là kết quả mong đợi mở đầu bằng 'Code generated by sqlc. DO NOT EDIT.'.
- endtoend\_test.go: cmpDirectory duyệt thư mục, bỏ sqlc.json và exec.json, so sánh từng file sinh ra; có chuẩn hoá xuống dòng Windows (lineEndings).
- TestReplay lấy URI Postgres/MySQL từ biến môi trường, không có thì thử khởi Docker; TestExamples chạy cùng cơ chế trên thư mục examples.

**Học được:**

- Dùng thư mục testdata làm ca kiểm thử: đầu vào và đầu ra mong đợi nằm cạnh nhau, thêm ca không cần viết code test.
- Chạy cùng đầu vào qua nhiều engine/driver để lộ khác biệt.
- Chuẩn hoá khác biệt nền tảng (xuống dòng, dấu gạch chéo) trước khi so sánh.
- Test cần CSDL thật lấy kết nối từ biến môi trường và tự dựng container khi thiếu.

**Cách áp dụng:** Đọc internal/endtoend/endtoend\_test.go (cmpDirectory), rồi một thư mục testdata nhỏ như insert\_select/postgresql/pgx/v5. Bắt chước cho bất kỳ công cụ sinh mã hay chuyển đổi nào có đầu vào và đầu ra xác định.

**Tránh/giới hạn:** Chỉ đọc, chưa chạy. Hồ sơ sqlc đã có trong catalog (id sqlc); mẫu này chỉ về khuôn test, không về công cụ. Phiên bản trong header mã sinh (v1.31.1) là của cây tại SHA này. Golden file lớn dễ bị 'cập nhật cho xanh' mà không xem; cần review diff.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `internal/endtoend/endtoend_test.go`, `internal/endtoend/testdata/insert_select/postgresql/pgx/v5/query.sql`, `internal/endtoend/testdata/insert_select/postgresql/pgx/v5/sqlc.json`, `internal/endtoend/testdata/insert_select/postgresql/pgx/v5/go/query.sql.go`.

## Atlas: bộ phân tích lint migration (analyzer + diagnostic có mã) (9/10)

**Là khuôn chuẩn cho:** Khuôn viết một bộ kiểm an toàn migration: analyzer nhỏ, chẩn đoán có mã, gợi ý sửa, kiểm thử bằng kịch bản CLI.

[liên kết](https://github.com/ariga/atlas/blob/151ad51ab77c0d56eb81666f25a871218325e596/sql/sqlcheck/sqlcheck.go) · `ariga/atlas` · license: Apache-2.0 (LICENSE đọc thật; tiêu đề tệp nguồn cũng ghi Apache 2.0) · ★ 8.877 (2026-12-18) · đọc mã tại `151ad51a`

Hồ sơ đầy đủ trong kho: [ariga-atlas](../34-backend-data-identity-integration/README.md#n2-ariga-atlas).

**Vì sao hay:**

- sqlcheck.go định nghĩa hợp đồng nhỏ: interface Analyzer (một hàm Analyze nhận Pass), NamedAnalyzer thêm Name(), Pass chứa File + Dev + Reporter; kết hợp nhiều analyzer qua kiểu `Analyzers`.
- Diagnostic có trường `Code` (ví dụ DS101) và `SuggestedFixes` kèm TextEdit theo dòng; Report tách Text/Desc/Diagnostics, có thẻ JSON.
- destructive.go khai báo 3 mã (DS101 schema, DS102 bảng, DS103 cột) và mặc định chặn: `az.Error = sqlx.P(true)`; bỏ qua đối tượng tạm thời (SpanTemporary) để tránh báo giả khi file tự tạo rồi xóa.
- cli-migrate-lint-destructive.txtar kiểm thử qua CLI: lệnh kỳ vọng thoát lỗi (`! atlas migrate lint ... --latest=2`), khớp từng dòng đầu ra gồm mã DS102, gợi ý và tóm tắt '2 diagnostics', cùng bộ migration nhúng trong cùng file.

**Học được:**

- Mỗi luật = một analyzer độc lập, có tên cấu hình được và cờ `error` bật/tắt được.
- Mọi cảnh báo có mã ổn định + link tài liệu + gợi ý sửa, không chỉ câu chữ.
- Giảm báo giả bằng phân tích tác động thực (span tạm thời) thay vì khớp chuỗi SQL.
- Kiểm thử đầu-cuối bằng tệp kịch bản txtar chứa cả input lẫn đầu ra mong đợi.

**Cách áp dụng:** Đọc sqlcheck.go (hợp đồng), destructive.go (một analyzer hoàn chỉnh), rồi txtar để thấy cách kiểm thử. Áp dụng khi viết linter cho migration, cấu hình hay mã sinh trong bất kỳ ngôn ngữ nào.

**Tránh/giới hạn:** Chưa đọc phần khai báo schema HCL của Atlas (chỉ đọc nhánh lint). Analyzer cần Dev database để chạy: ràng buộc kiến trúc không bỏ được. Không chạy thử. Không sao chép logo/tên Atlas; tài liệu atlasgo.io không thuộc repo này.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `sql/sqlcheck/sqlcheck.go`, `sql/sqlcheck/destructive/destructive.go`, `internal/integration/testdata/sqlite/cli-migrate-lint-destructive.txtar`.

## pgroll: vòng đời migration expand/contract (9/10)

**Là khuôn chuẩn cho:** Khuôn migration Postgres không downtime: mỗi thao tác có Start/Complete/Rollback/Validate và hai phiên bản schema cùng tồn tại.

[liên kết](https://github.com/xataio/pgroll/blob/448b29ba2215da4619d2eb8ee543957c6acfa95a/pkg/migrations/migrations.go) · `xataio/pgroll` · license: Apache-2.0 (LICENSE; file Go có SPDX-License-Identifier: Apache-2.0) · ★ 6.648 (2026-12-18) · đọc mã tại `448b29ba`

**Vì sao hay:**

- pkg/migrations/migrations.go: interface Operation tách Start (chỉ thêm, đủ cho schema mới), Complete (thay đổi phá vỡ sau khi bản cũ hết dùng), Rollback (chỉ hoàn tác Start) và Validate.
- Migration.Validate chặn thao tác 'isolated' đi chung thao tác khác (IsolatedOperation) và báo lỗi mô tả rõ.
- UpdateVirtualSchema chạy Start trên FakeDB để cập nhật schema trong bộ nhớ mà không đụng CSDL thật.
- docs/concepts.md giải thích hai pha, mỗi migration tạo một schema Postgres chứa view, cột trùng được đồng bộ bằng backfill và trigger.
- examples/18\_change\_column\_type.yaml: đổi kiểu cột phải khai báo cả up và down (CAST hai chiều).

**Học được:**

- Chia thay đổi schema thành pha thêm vào rồi pha dọn dẹp, giữa hai pha cả client cũ và mới đều chạy được.
- Mỗi thao tác khai báo bắt buộc đường lùi (down) cho dữ liệu ghi từ schema mới.
- Validate trước khi chạy trên schema ảo trong bộ nhớ.
- Mô tả migration bằng YAML/JSON khai báo, có thư mục examples đánh số.

**Cách áp dụng:** Đọc docs/concepts.md rồi pkg/migrations/migrations.go và vài file examples/\*.yaml. Dùng khi cần đổi schema Postgres đang chạy mà không dừng dịch vụ.

**Tránh/giới hạn:** Chỉ đọc, chưa chạy. Chỉ Postgres. Brand-kit trong repo (logo, banner) là thương hiệu, không sao chép. Cơ chế view và trigger làm tăng tải ghi trong thời gian cửa sổ chuyển; chưa đo.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE`, `docs/concepts.md`, `pkg/migrations/migrations.go`, `examples/18_change_column_type.yaml`.
