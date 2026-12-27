<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Cơ sở dữ liệu và migration (16 mẫu)

Mẫu công cụ schema, migration, truy vấn có kiểu và quy ước làm việc với CSDL. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## TypeORM: bộ tiện ích test đa driver (enabledDrivers, dropSchema, reloadTestingDatabases) (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để một test chức năng chạy lặp qua mọi CSDL được cấu hình, và giới hạn hoặc loại driver cho từng test.

[liên kết](https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/test/utils/test-utils.ts) · `typeorm/typeorm` · license: MIT · ★ 36.704 (2026-12-18) · đọc mã tại `a68efbac`

Hồ sơ đầy đủ trong kho: [typeorm-typeorm](../34-backend-data-identity-integration/README.md#anhkysuai-typeorm-typeorm).

**Vì sao hay:**

- test-utils.ts (612 dòng) xuất createTestingConnections, closeTestingConnections, reloadTestingDatabases; TestingOptions có enabledDrivers, disabledDrivers (áp sau enabledDrivers, ghi chú dùng để loại một driver mà không liệt kê mọi driver khác), schemaCreate, dropSchema, entities, migrations.
- Cấu hình kết nối đọc từ ormconfig.json (getTypeOrmConfig) và mỗi kết nối có cờ skip và disabledIfNotEnabledImplicitly nên driver khó chạy chỉ bật khi test nêu rõ.
- column-collation-mssql.test.ts chỉ gồm mssql qua enabledDrivers: ["mssql"], dùng before tạo kết nối, beforeEach reloadTestingDatabases, after đóng, rồi Promise.all trên mọi dataSource.
- migrations/generate-command/command.test.ts kiểm hai ca: sơ đồ khác mô hình thì sinh upQueries/downQueries > 0, sau build() thì cả hai bằng 0 — bất biến của sinh migration.

**Học được:**

- Mỗi test lặp qua danh sách dataSource, bật tắt driver bằng enabledDrivers/disabledDrivers thay vì rẽ nhánh trong thân test.
- Tách vòng đời: tạo kết nối một lần (before), làm sạch dữ liệu mỗi ca (reloadTestingDatabases), đóng ở after.
- Driver tốn kém bật ngầm định bằng cờ riêng (disabledIfNotEnabledImplicitly).
- Kiểm sinh migration bằng cặp bất biến: có diff thì có truy vấn, đã đồng bộ thì không còn gì.

**Cách áp dụng:** Đọc TestingOptions và createTestingConnections trong test-utils.ts rồi hai test mẫu trong test/functional. Dùng khi dựng bộ test chạy trên nhiều CSDL cho ORM hoặc thư viện dữ liệu.

**Tránh/giới hạn:** Phụ thuộc ormconfig.json và chuẩn mocha/chai của repo (không sao chép nguyên). Chưa chạy test; chưa đọc phần setup kết nối theo từng loại driver.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/typeorm/test/utils/test-utils.ts`, `packages/typeorm/test/functional/database-schema/column-collation/mssql/column-collation-mssql.test.ts`, `packages/typeorm/test/functional/migrations/generate-command/command.test.ts`.

Nguồn ghim: [packages/typeorm/test/utils/test-utils.ts](<https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/test/utils/test-utils.ts>), [packages/typeorm/test/functional/database-schema/column-collation/mssql/column-collation-mssql.test.ts](<https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/test/functional/database-schema/column-collation/mssql/column-collation-mssql.test.ts>), [packages/typeorm/test/functional/migrations/generate-command/command.test.ts](<https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/test/functional/migrations/generate-command/command.test.ts>).

## TypeORM: MigrationExecutor với ba chế độ giao dịch all/each/none và cờ ghi đè từng migration (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để quyết định phạm vi giao dịch của migration: toàn lượt, từng cái hoặc không, và xử lý xung đột khi một migration tự ghi đè.

[liên kết](https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/src/migration/MigrationExecutor.ts) · `typeorm/typeorm` · license: MIT · ★ 36.704 (2026-12-18) · đọc mã tại `a68efbac`

Hồ sơ đầy đủ trong kho: [typeorm-typeorm](../34-backend-data-identity-integration/README.md#anhkysuai-typeorm-typeorm).

**Vì sao hay:**

- MigrationExecutor.ts (763 dòng) khai báo `transaction: "all" | "none" | "each" = "all"` kèm mô tả ba chế độ, cộng cờ `fake` để ghi nhận migration đã chạy mà không thực thi.
- Khi chế độ là all mà migration có `instance.transaction` khác undefined, code ném ForbiddenTransactionModeOverrideError (file riêng trong src/error) liệt kê tên các migration, vì chủ ý không phân giải được; lỗi cũng được ghi qua logger.logMigration.
- Bảng tra txModeDefault {each: true, none: false, all: false} đặt mặc định từng migration ở một chỗ, rồi mỗi migration lấy `instanceTx` nếu có.
- Cờ transactionStartedByUs đảm bảo chỉ commit/rollback giao dịch do chính executor mở, và khi rollback lỗi thì vẫn ném lỗi gốc.
- Trong code có dòng chú thích bị tắt kiểm tra timestamp mới-cũ (commented-out), tức hiện cho phép migration timestamp cũ hơn lần chạy cuối.

**Học được:**

- Đặt chế độ giao dịch ở ba mức rõ nghĩa (all/each/none) và để migration chỉ ghi đè khi chế độ toàn cục cho phép.
- Gặp ý đồ không phân giải được thì ném lỗi định danh liệt kê các migration vi phạm, không đoán.
- Chỉ đóng giao dịch mình mở; luôn ném lỗi gốc khi rollback cũng lỗi.
- Cung cấp chế độ fake để đánh dấu migration đã áp dụng thủ công.

**Cách áp dụng:** Đọc đoạn run() trong MigrationExecutor.ts quanh việc tính txModeDefault, rồi ForbiddenTransactionModeOverrideError.ts. Dùng khi thiết kế cấu hình giao dịch cho trình chạy migration.

**Tránh/giới hạn:** Không có khoá chống chạy song song trong đoạn đã đọc (chưa xác minh toàn bộ file). Lưu ý dòng kiểm tra timestamp đang bị comment, đừng sao chép coi như chuẩn.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/typeorm/src/migration/MigrationExecutor.ts`, `packages/typeorm/src/error/ForbiddenTransactionModeOverrideError.ts`, `packages/typeorm/test/functional/migrations/generate-command/command.test.ts`.

Nguồn ghim: [packages/typeorm/src/migration/MigrationExecutor.ts](<https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/src/migration/MigrationExecutor.ts>), [packages/typeorm/src/error/ForbiddenTransactionModeOverrideError.ts](<https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/src/error/ForbiddenTransactionModeOverrideError.ts>), [packages/typeorm/test/functional/migrations/generate-command/command.test.ts](<https://github.com/typeorm/typeorm/blob/a68efbacdfceca3f2b76ffcbdf7de7c1ab8b09a5/packages/typeorm/test/functional/migrations/generate-command/command.test.ts>).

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

Nguồn ghim: [drizzle-orm/src/column-builder.ts](<https://github.com/drizzle-team/drizzle-orm/blob/3bcb6a27ec1f4f1602aeeb0af2f5aec61010d72d/drizzle-orm/src/column-builder.ts>), [drizzle-orm/src/table.ts](<https://github.com/drizzle-team/drizzle-orm/blob/3bcb6a27ec1f4f1602aeeb0af2f5aec61010d72d/drizzle-orm/src/table.ts>), [drizzle-orm/src/pg-core/columns/text.ts](<https://github.com/drizzle-team/drizzle-orm/blob/3bcb6a27ec1f4f1602aeeb0af2f5aec61010d72d/drizzle-orm/src/pg-core/columns/text.ts>), [drizzle-orm/src/pg-core/table.ts](<https://github.com/drizzle-team/drizzle-orm/blob/3bcb6a27ec1f4f1602aeeb0af2f5aec61010d72d/drizzle-orm/src/pg-core/table.ts>).

## Sequelize: bảng năng lực dialect (DialectSupports) kế thừa và mở rộng theo từng CSDL (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để mô tả khác biệt giữa các CSDL bằng một bản đồ năng lực có kiểu, thay vì rải điều kiện theo tên dialect trong lõi.

[liên kết](https://github.com/sequelize/sequelize/blob/6f4cca6a74639b5d057f3823359489b52902191e/packages/core/src/abstract-dialect/dialect.ts) · `sequelize/sequelize` · license: MIT · ★ 30.361 (2026-12-18) · đọc mã tại `6f4cca6a`

Hồ sơ đầy đủ trong kho: [sequelize-sequelize](../34-backend-data-identity-integration/README.md#anhkysuai-sequelize-sequelize).

**Vì sao hay:**

- dialect.ts định nghĩa kiểu DialectSupports (hàng chục cờ như 'DEFAULT VALUES', 'ON DUPLICATE KEY', 'ORDER NULLS', constraints, index, inserts, dataTypes) và AbstractDialect.supports đóng băng bằng freezeDeep, có chú thích cảnh báo khi đổi mặc định phải rà lại mọi dialect.
- extendSupport(supportsOverwrite) gộp sâu bản sao của bản đồ cha với phần ghi đè, nên mỗi dialect chỉ khai báo chỗ khác.
- packages/postgres/src/dialect.ts đặt supports = extendSupport({maxTableAliasLength: 63, 'DEFAULT VALUES': true, 'ON DUPLICATE KEY': false, returnValues: 'returning', index: {concurrently: true...}}), và có 9 dialect (db2, ibmi, mariadb, mssql, mysql, oracle, postgres, snowflake, sqlite3) cùng dùng khuôn đó.
- Test tích hợp dùng bản đồ này để bỏ qua ca không hợp dialect (69 tệp test/integration chứa `supports.`), và dev/ có sẵn compose cho bản 'oldest' và 'latest' của từng CSDL (ví dụ postgres 11 và 18) kèm CONTRIBUTING mô tả lệnh start-\*-oldest/latest.

**Học được:**

- Mô tả khả năng của từng CSDL bằng dữ liệu (bảng cờ có kiểu, đóng băng) và để lõi hỏi `dialect.supports`, không hỏi tên dialect.
- Dialect con chỉ khai báo phần khác biệt qua hàm gộp sâu từ bản cha; ghi chú trong lớp cha nhắc cập nhật các con khi đổi mặc định.
- Test bỏ qua theo năng lực thay vì theo tên engine.
- Hỗ trợ cả phiên bản cũ nhất và mới nhất của mỗi CSDL bằng hai bộ compose riêng.

**Cách áp dụng:** Đọc DialectSupports và extendSupport trong dialect.ts, rồi supports của postgres/sqlite3 dialect.ts. Dùng khi thiết kế lớp trừu tượng đa CSDL (ORM, query builder, công cụ migration).

**Tránh/giới hạn:** Bản đồ rất lớn và có thể khó bảo trì; số 69 là số tệp khớp `supports.` do tôi đếm bằng grep. Chưa đọc cách dùng trong query-generator và chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/core/src/abstract-dialect/dialect.ts`, `packages/postgres/src/dialect.ts`, `dev/postgres/oldest/docker-compose.yml`, `CONTRIBUTING.md`.

Nguồn ghim: [packages/core/src/abstract-dialect/dialect.ts](<https://github.com/sequelize/sequelize/blob/6f4cca6a74639b5d057f3823359489b52902191e/packages/core/src/abstract-dialect/dialect.ts>), [packages/postgres/src/dialect.ts](<https://github.com/sequelize/sequelize/blob/6f4cca6a74639b5d057f3823359489b52902191e/packages/postgres/src/dialect.ts>), [dev/postgres/oldest/docker-compose.yml](<https://github.com/sequelize/sequelize/blob/6f4cca6a74639b5d057f3823359489b52902191e/dev/postgres/oldest/docker-compose.yml>), [CONTRIBUTING.md](<https://github.com/sequelize/sequelize/blob/6f4cca6a74639b5d057f3823359489b52902191e/CONTRIBUTING.md>).

## Knex: bảng khoá migration, kiểm danh sách và giao dịch theo từng migration (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho trình chạy migration phải chạy trên nhiều loại CSDL không có advisory lock chung: bảng khoá một dòng, kiểm tệp bị thiếu, chọn giao dịch theo từng tệp.

[liên kết](https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/lib/migrations/migrate/Migrator.js) · `knex/knex` · license: MIT · ★ 20.326 (2026-12-18) · đọc mã tại `e25d54bc`

Hồ sơ đầy đủ trong kho: [knex-knex](../34-backend-data-identity-integration/README.md#anhkysuai-knex-knex).

**Vì sao hay:**

- Migrator.js (762 dòng): \_lockMigrations chạy UPDATE ... WHERE is\_locked = 0 và coi rowCount khác 1 là đã bị khoá; lỗi này bọc thành LockError tên 'MigrationLocked' và khi lỗi là LockError thì KHÔNG nhả khoá (chỉ lỗi khác mới nhả), kèm gợi ý `knex migrate:unlock`.
- table-creator.js tạo hai bảng (migrations: name, batch, migration\_time; và bảng khoá index/is\_locked) rồi chèn dòng is\_locked: 0, tất cả idempotent bằng hasTable.
- validateMigrationList ném lỗi 'The migration directory is corrupt, the following files are missing' khi bản ghi đã chạy không còn tệp; có cờ disableMigrationsListValidation để tắt.
- \_useTransaction đọc `config.transaction` từ chính module migration, nên từng tệp có thể tắt giao dịch; riêng cockroachdb thì không lấy khoá trong giao dịch (canGetLockInTransaction).
- migration-integration.spec.js (1589 dòng) cùng các thư mục fixture test\_per\_migration\_trx\_disabled, test\_with\_missing\_first\_migration, test\_with\_invalid phản ánh từng nhánh hành vi trên.

**Học được:**

- Khi không có khoá cấp CSDL, dùng bảng khoá một dòng với cập nhật có điều kiện; chỉ nhả khoá khi chính mình là bên đã giữ.
- Từ chối chạy khi sổ ghi đã chạy tham chiếu tệp không còn tồn tại.
- Cho từng migration khai báo có chạy trong giao dịch hay không; mặc định theo cấu hình chung.
- Mỗi nhánh hành vi (thiếu tệp đầu, giao dịch từng tệp, tệp lỗi cấu trúc) có thư mục fixture riêng để test.

**Cách áp dụng:** Đọc \_runBatch, \_getLock/\_lockMigrations trong Migrator.js rồi table-creator.js. Dùng khi tự viết trình chạy migration hoặc khoá triển khai cho CSDL thiếu advisory lock.

**Tránh/giới hạn:** Khoá bảng có thể kẹt vĩnh viễn nếu tiến trình chết (vì vậy có migrate:unlock) — không phù hợp nếu cần tự hết hạn. Chưa chạy test đa CSDL.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `lib/migrations/migrate/Migrator.js`, `lib/migrations/migrate/table-creator.js`, `lib/migrations/migrate/stub/ts.stub`.

Nguồn ghim: [lib/migrations/migrate/Migrator.js](<https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/lib/migrations/migrate/Migrator.js>), [lib/migrations/migrate/table-creator.js](<https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/lib/migrations/migrate/table-creator.js>), [lib/migrations/migrate/stub/ts.stub](<https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/lib/migrations/migrate/stub/ts.stub>).

## Knex: ma trận CI nhiều CSDL x nhiều phiên bản Node với một biến DB (10/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để chạy cùng một bộ test tích hợp trên chín driver CSDL: biến môi trường DB chọn dialect, docker compose dựng dịch vụ, cấu hình test tập trung ở một knexfile.

[liên kết](https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/.github/workflows/integration-tests.yml) · `knex/knex` · license: MIT · ★ 20.326 (2026-12-18) · đọc mã tại `e25d54bc`

Hồ sơ đầy đủ trong kho: [knex-knex](../34-backend-data-identity-integration/README.md#anhkysuai-knex-knex).

**Vì sao hay:**

- integration-tests.yml (171 dòng): matrix node-version [22.x, 20.x, 18.x, 16.x] nhân database-type gồm postgres, pgnative, mysql, mariadb, mssql, sqlite3, cockroachdb, better-sqlite3, oracledb; exclude cặp mariadb với Node 18/16 kèm ghi chú lý do.
- Bước dựng DB có điều kiện: chỉ các dịch vụ không phải sqlite chạy `docker compose ... up --detach` rồi một dịch vụ `wait<tên>` chờ sẵn sàng, cuối cùng `down`; npm install có vòng thử lại 3 lần.
- test/knexfile.js đọc process.env.DB để chọn danh sách dialect (mặc định nhiều driver), và đặt pool riêng cho SQLite với `PRAGMA foreign_keys = ON` trong afterCreate, MySQL đặt sql\_mode TRADITIONAL, nên khác biệt hành vi được chuẩn hoá trước khi test.
- package.json có script riêng cho từng dialect (test:postgres, test:mysql ... đều là `cross-env DB=<x> npm run test:db`); oracle bị cho phép lỗi tạm thời kèm chú thích tên người và lý do ngay trong workflow.

**Học được:**

- Một biến môi trường chọn CSDL, mọi dialect dùng chung bộ test; mỗi dialect có script npm riêng để chạy cục bộ.
- Chuẩn hoá cấu hình phiên (foreign\_keys, sql\_mode) trong afterCreate của pool để test không phụ thuộc mặc định của từng engine.
- Dùng exclude có chú thích cho cặp không được hỗ trợ và ghi rõ nợ kỹ thuật (oracle) thay vì tắt âm thầm.
- Dịch vụ CSDL dựng bằng compose kèm bước wait riêng.

**Cách áp dụng:** Đọc integration-tests.yml cùng test/knexfile.js và các script test:\* trong package.json. Dùng khi dựng CI cho thư viện hỗ trợ nhiều CSDL.

**Tránh/giới hạn:** Oracle đang cho phép thất bại tạm thời trong workflow (chủ động ghi chú); không sao chép tên người/ghi chú. Chưa đọc scripts/docker-compose.yml.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `.github/workflows/integration-tests.yml`, `test/knexfile.js`, `package.json`.

Nguồn ghim: [.github/workflows/integration-tests.yml](<https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/.github/workflows/integration-tests.yml>), [test/knexfile.js](<https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/test/knexfile.js>), [package.json](<https://github.com/knex/knex/blob/e25d54bcb707714a17f5a5744eba5c4246bb4d1d/package.json>).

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

Nguồn ghim: [database/driver.go](<https://github.com/golang-migrate/migrate/blob/a746b101346e08a053e579a1a9259b79ecd8a9fd/database/driver.go>), [database/testing/testing.go](<https://github.com/golang-migrate/migrate/blob/a746b101346e08a053e579a1a9259b79ecd8a9fd/database/testing/testing.go>), [MIGRATIONS.md](<https://github.com/golang-migrate/migrate/blob/a746b101346e08a053e579a1a9259b79ecd8a9fd/MIGRATIONS.md>), [LICENSE](<https://github.com/golang-migrate/migrate/blob/a746b101346e08a053e579a1a9259b79ecd8a9fd/LICENSE>).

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

Nguồn ghim: [internal/endtoend/endtoend\_test.go](<https://github.com/sqlc-dev/sqlc/blob/2f3020603c46f727de05b307e148e4b2e40e7d1a/internal/endtoend/endtoend_test.go>), [internal/endtoend/testdata/insert\_select/postgresql/pgx/v5/query.sql](<https://github.com/sqlc-dev/sqlc/blob/2f3020603c46f727de05b307e148e4b2e40e7d1a/internal/endtoend/testdata/insert_select/postgresql/pgx/v5/query.sql>), [internal/endtoend/testdata/insert\_select/postgresql/pgx/v5/sqlc.json](<https://github.com/sqlc-dev/sqlc/blob/2f3020603c46f727de05b307e148e4b2e40e7d1a/internal/endtoend/testdata/insert_select/postgresql/pgx/v5/sqlc.json>), [internal/endtoend/testdata/insert\_select/postgresql/pgx/v5/go/query.sql.go](<https://github.com/sqlc-dev/sqlc/blob/2f3020603c46f727de05b307e148e4b2e40e7d1a/internal/endtoend/testdata/insert_select/postgresql/pgx/v5/go/query.sql.go>).

## Kysely: test kiểu (tsd, vitest) và ma trận phiên bản TypeScript cho trình dựng truy vấn (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để chứng minh API truy vấn an toàn kiểu: test tập trung vào kiểu suy ra, chạy trên nhiều phiên bản TypeScript trong CI.

[liên kết](https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/test/typings/test-d/delete-query-builder.test-d.ts) · `kysely-org/kysely` · license: MIT · ★ 14.439 (2026-12-18) · đọc mã tại `a4f4075e`

**Vì sao hay:**

- test/typings/test-d có 32 tệp, mỗi tệp dùng expectType/expectError của tsd (tổng 903 dòng gọi) trên một lược đồ mẫu chung shared.d.ts (Database với person, pet, toy, book...).
- delete-query-builder.test-d.ts xác nhận kiểu trả về từng biến thể (executeTakeFirst cho DeleteResult, using, innerJoin, leftJoin) thay vì chạy truy vấn thật.
- test.yml job typescript-version: matrix gồm ~5.4.0/tsd 0.31.2, ~5.8.0, ~5.9.0, ~6.0.0, ~7.0.0 và rc; bước override-tsconfig-target hạ target để tương thích, rồi chạy cả vitest typing lẫn tsd và build test node bằng compiler đó.
- package.json tách script test:typings (tsd test/typings), test:typings:vitest, test:esmimports, test:exports (attw --profile esm-only), nên kiểm cả kiểu lẫn cấu trúc xuất gói.

**Học được:**

- Kiểm kiểu suy ra của truy vấn bằng expectType/expectError trên một lược đồ DB mẫu dùng chung cho mọi test.
- Ma trận phiên bản compiler gồm cả bản rc để bắt hồi quy kiểu sớm; chỗ tsd chưa hỗ trợ thì để tsd-version rỗng và chỉ chạy vitest.
- Kiểm thêm xuất gói (are-the-types-wrong, import ESM) như bước CI riêng.
- Mỗi thao tác SQL (delete, insert, update, merge, alter-table) có tệp test-d riêng.

**Cách áp dụng:** Đọc shared.d.ts, rồi một tệp test-d, rồi job typescript-version trong test.yml. Dùng cho bất kỳ thư viện truy vấn/ORM TypeScript nào cần bảo đảm kiểu.

**Tránh/giới hạn:** Tsd chỉ hợp TypeScript tới bản được ghi trong matrix; repo chuyển dần sang vitest typing. Chưa chạy tsd. Số 903 là số dòng khớp expectType/expectError do tôi đếm bằng grep, không phải số ca độc lập.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `test/typings/shared.d.ts`, `test/typings/test-d/delete-query-builder.test-d.ts`, `.github/workflows/test.yml`, `package.json`.

Nguồn ghim: [test/typings/shared.d.ts](<https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/test/typings/shared.d.ts>), [test/typings/test-d/delete-query-builder.test-d.ts](<https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/test/typings/test-d/delete-query-builder.test-d.ts>), [.github/workflows/test.yml](<https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/.github/workflows/test.yml>), [package.json](<https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/package.json>).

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

Nguồn ghim: [sql/sqlcheck/sqlcheck.go](<https://github.com/ariga/atlas/blob/151ad51ab77c0d56eb81666f25a871218325e596/sql/sqlcheck/sqlcheck.go>), [sql/sqlcheck/destructive/destructive.go](<https://github.com/ariga/atlas/blob/151ad51ab77c0d56eb81666f25a871218325e596/sql/sqlcheck/destructive/destructive.go>), [internal/integration/testdata/sqlite/cli-migrate-lint-destructive.txtar](<https://github.com/ariga/atlas/blob/151ad51ab77c0d56eb81666f25a871218325e596/internal/integration/testdata/sqlite/cli-migrate-lint-destructive.txtar>).

## dbmate: khoá migration bằng advisory lock gắn một kết nối duy nhất (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để nhiều tiến trình triển khai chạy migration cùng lúc mà không giẫm nhau: khoá cấp phiên trên đúng một kết nối, mất kết nối thì lỗi chứ không chạy tiếp không có khoá.

[liên kết](https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/driver/postgres/postgres.go) · `amacneil/dbmate` · license: MIT · ★ 7.599 (2026-12-18) · đọc mã tại `10b8a439`

**Vì sao hay:**

- postgres.go (683 dòng) tạo lockedConnector: Connect lấy khoá bằng `set lock_timeout; select pg_advisory_lock(...); reset lock_timeout` rồi từ chối kết nối lần hai (errMigrationLockLost), nên kết nối bị cắt giữa chừng trở thành lỗi ở câu lệnh kế tiếp.
- Pool bị ép SetMaxOpenConns(1) và Ping ngay khi mở để lỗi lấy khoá hiện ở đầu, mã lỗi 55P03 (lock\_not\_available) được dịch thành thông báo hết hạn chờ có gợi ý kiểm tra tiến trình khác.
- db.go ghi rõ thứ tự: danh sách migration đã áp dụng phải đọc SAU khi có khoá, nếu không tiến trình chờ sẽ áp dụng lại việc tiến trình giữ khoá vừa làm.
- driver.go tách giao diện tuỳ chọn DriverMigrationLock; trình điều khiển không hỗ trợ (Redshift, Spanner) trả ErrMigrationLockUnsupported thay vì giả vờ khoá.
- postgres\_test.go (TestPostgresMigrationLock) và db\_test.go (TestMigrateWithLock) kiểm bằng phiên thứ hai: khoá giữ qua nhiều giao dịch, nhả khi đóng, chờ 200ms rồi lỗi hết hạn.

**Học được:**

- Khoá cả lượt migrate ở cấp phiên (advisory lock) trên một kết nối riêng, không phải khoá trong giao dịch, để nó sống qua nhiều giao dịch migration.
- Cho lấy khoá có thời hạn (lock\_timeout) rồi đặt lại ngay để thời hạn không rò vào chính migration.
- Đọc trạng thái đã áp dụng sau khi nắm khoá; kết nối mất khoá phải lỗi to, không tự nối lại ngầm.
- Kiểm khoá bằng phiên thứ hai thật (pg\_try\_advisory\_lock, đếm pg\_locks) và dùng Eventually vì máy chủ nhả khoá chậm hơn lúc đóng.

**Cách áp dụng:** Đọc phần lockedConnector và OpenWithMigrationLock trong postgres.go, rồi migrate() trong db.go. Dùng khi viết trình chạy migration hoặc job khởi động chạy migrate song song nhiều bản sao trên Postgres.

**Tránh/giới hạn:** Mã chỉ đúng cho Postgres; MySQL dùng cơ chế khác (chưa đọc). Khoá toàn cục cố định 48372615 theo từng CSDL, không hợp nếu nhiều công cụ dùng chung khoá. Chưa chạy test (cần Postgres thật).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `pkg/driver/postgres/postgres.go`, `pkg/dbmate/driver.go`, `pkg/dbmate/db.go`, `pkg/driver/postgres/postgres_test.go`, `pkg/dbmate/db_test.go`.

Nguồn ghim: [pkg/driver/postgres/postgres.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/driver/postgres/postgres.go>), [pkg/dbmate/driver.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/dbmate/driver.go>), [pkg/dbmate/db.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/dbmate/db.go>), [pkg/driver/postgres/postgres\_test.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/driver/postgres/postgres_test.go>), [pkg/dbmate/db\_test.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/dbmate/db_test.go>).

## dbmate: tệp migration SQL một khối up/down và bộ phân tích có lỗi định danh (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn cho định dạng migration thuần SQL: một tệp chứa cả chiều lên và chiều xuống, tuỳ chọn từng khối đặt ngay trên dòng chỉ thị, bộ phân tích từ chối tệp sai bằng lỗi có tên.

[liên kết](https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/dbmate/migration.go) · `amacneil/dbmate` · license: MIT · ★ 7.599 (2026-12-18) · đọc mã tại `10b8a439`

**Vì sao hay:**

- migration.go (274 dòng) định nghĩa đúng 5 lỗi hằng (ErrParseMissingUp, ErrParseMissingDown, ErrParseWrongOrder, ErrParseUnexpectedStmt, ErrParseMultipleDown), mỗi lỗi nói rõ quy tắc bị vi phạm nên người viết migration sửa được ngay.
- Tuỳ chọn giao dịch nằm trên chính dòng chỉ thị (`-- migrate:up transaction:false`), mặc định bật giao dịch (hàm Transaction() trả true trừ khi giá trị là "false"); lệnh như ALTER TYPE ... ADD VALUE cần chạy ngoài giao dịch nên không phải đổi cấu hình toàn cục.
- migration\_test.go (295 dòng) kiểm từng ca biên bằng t.Run có tên mô tả: dấu BOM đầu tệp, `--migrate:up` không có dấu cách, nhiều khối up/down trong một tệp, lỗi ErrParseMultipleDown bằng require.ErrorIs.
- Parse() bọc lỗi kèm gợi ý khi phát hiện bảng mã không phải UTF-8 (detectUnsupportedEncoding), nghĩa là lỗi phân tích được làm thân thiện thay vì chỉ báo thiếu chỉ thị.

**Học được:**

- Dùng một tệp hai chiều (up và down) với chỉ thị là bình luận SQL, để công cụ không cần ngôn ngữ riêng cho migration.
- Mỗi quy tắc định dạng bị vi phạm có một biến lỗi hằng riêng để test bằng ErrorIs và để người dùng đọc thông báo là hiểu.
- Đặt tuỳ chọn thực thi (giao dịch) cạnh khối nó áp dụng, mặc định an toàn, cho phép tắt từng khối.
- Viết test bảng ca biên cho bộ phân tích: BOM, khoảng trắng, nhiều khối, câu lệnh đứng trước chỉ thị đầu.

**Cách áp dụng:** Đọc migration.go rồi migration\_test.go; bắt chước tập lỗi hằng và quy ước chỉ thị khi viết công cụ migration SQL, trình tạo tệp migration, hoặc linter cho thư mục migrations.

**Tránh/giới hạn:** Chỉ tham khảo thiết kế, tự viết lại mã Go. Chưa đọc thứ tự áp dụng theo tên tệp ở FindMigrations đến nơi đến chốn; không chạy test của repo vì cần nhiều loại CSDL.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `pkg/dbmate/migration.go`, `pkg/dbmate/migration_test.go`, `pkg/dbmate/db.go`, `README.md`.

Nguồn ghim: [pkg/dbmate/migration.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/dbmate/migration.go>), [pkg/dbmate/migration\_test.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/dbmate/migration_test.go>), [pkg/dbmate/db.go](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/pkg/dbmate/db.go>), [README.md](<https://github.com/amacneil/dbmate/blob/10b8a439e87b3e05d32d388a223817b28c90d3f5/README.md>).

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

Nguồn ghim: [pkg/migrations/migrations.go](<https://github.com/xataio/pgroll/blob/448b29ba2215da4619d2eb8ee543957c6acfa95a/pkg/migrations/migrations.go>), [docs/concepts.md](<https://github.com/xataio/pgroll/blob/448b29ba2215da4619d2eb8ee543957c6acfa95a/docs/concepts.md>), [examples/18\_change\_column\_type.yaml](<https://github.com/xataio/pgroll/blob/448b29ba2215da4619d2eb8ee543957c6acfa95a/examples/18_change_column_type.yaml>), [LICENSE](<https://github.com/xataio/pgroll/blob/448b29ba2215da4619d2eb8ee543957c6acfa95a/LICENSE>).

## Alembic: autogenerate theo bộ so sánh cắm được và Rewriter (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để sinh migration tự động từ diff giữa mô hình và CSDL: mỗi loại so sánh là một plugin đăng ký có ưu tiên, kết quả là cây thao tác có thể viết lại trước khi in ra mã.

[liên kết](https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/autogenerate/compare/__init__.py) · `sqlalchemy/alembic` · license: MIT · ★ 4.512 (2026-12-18) · đọc mã tại `a117ad8d`

**Vì sao hay:**

- compare/\_\_init\_\_.py nạp từng mô-đun (tables, types, constraints, server\_defaults, comments, schema) bằng Plugin.setup\_plugin\_from\_module; riêng checkconstraint\_byname nằm ở alembic.ext để phải bật tường minh (ghi chú trong file nêu lý do không khớp wildcard mặc định).
- compare/types.py đăng ký \_user\_compare\_type với DispatchPriority.FIRST và \_dialect\_impl\_compare\_type với DispatchPriority.LAST, tức hook của người dùng chạy trước mặc định của dialect.
- AutogenContext.\_\_init\_\_ rẽ nhánh comparators.branch() của bộ đăng ký toàn cục rồi nạp theo `autogenerate_plugins`, nên mỗi lần chạy có tập so sánh riêng và plugin bên thứ ba không làm bẩn trạng thái chung.
- rewriter.py (233 dòng) cho phép chuỗi hàm viết lại từng chỉ thị (AddColumnOp, CreateTableOp...) trả về một, nhiều hoặc không thao tác; api.py chặn as\_sql=True với thông báo rằng autogenerate cần truy vấn CSDL.
- Có bộ suite dùng lại cho dialect ngoài: alembic/testing/suite (test\_autogen\_diffs.py, test\_autogen\_fks.py...) với fixture ModelOne dựng bằng Table/Column.

**Học được:**

- Chia bộ so sánh schema thành nhiều hàm nhỏ theo đối tượng (bảng, cột, kiểu, ràng buộc), đăng ký theo mức ưu tiên thay vì một hàm khổng lồ.
- Đầu ra trung gian là cây thao tác (UpgradeOps/DowngradeOps), đảo ngược thành downgrade bằng reverse\_into, tách khỏi bước render mã.
- Mở móc process\_revision\_directives/Rewriter để người dùng lọc hoặc đổi thao tác mà không sửa lõi.
- Tính năng gây tranh cãi (so sánh CHECK theo tên) để dạng opt-in.

**Cách áp dụng:** Đọc compare/\_\_init\_\_.py, rồi compare/types.py và api.py (AutogenContext), cuối cùng rewriter.py. Dùng khi thiết kế công cụ diff schema hoặc hệ thống plugin có thứ tự ưu tiên.

**Tránh/giới hạn:** Mã phụ thuộc SQLAlchemy Inspector; chỉ lấy kiến trúc. Chưa đọc render.py (1216 dòng) và compare/constraints.py kỹ; chưa chạy suite.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `alembic/autogenerate/compare/__init__.py`, `alembic/autogenerate/compare/types.py`, `alembic/autogenerate/api.py`, `alembic/autogenerate/rewriter.py`, `alembic/testing/suite/_autogen_fixtures.py`.

Nguồn ghim: [alembic/autogenerate/compare/\_\_init\_\_.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/autogenerate/compare/__init__.py>), [alembic/autogenerate/compare/types.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/autogenerate/compare/types.py>), [alembic/autogenerate/api.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/autogenerate/api.py>), [alembic/autogenerate/rewriter.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/autogenerate/rewriter.py>), [alembic/testing/suite/\_autogen\_fixtures.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/testing/suite/_autogen_fixtures.py>).

## Alembic: batch_alter_table kiểu tạo lại bảng (move and copy) cho SQLite (9/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để thay đổi cấu trúc bảng ở CSDL không có ALTER đầy đủ (SQLite): phản chiếu bảng, dựng bảng tạm, chép dữ liệu, xoá bảng cũ, đổi tên, dựng lại chỉ mục.

[liên kết](https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/operations/batch.py) · `sqlalchemy/alembic` · license: MIT · ★ 4.512 (2026-12-18) · đọc mã tại `a117ad8d`

**Vì sao hay:**

- batch.py (791 dòng): recreate chỉ nhận 'auto', 'always', 'never', ném ValueError nếu khác; 'auto' hỏi requires\_recreate\_in\_batch của dialect, nên chỉ SQLite mới tạo lại bảng khi có thao tác khác ngoài add\_column.
- ApplyBatchImpl.\_create dựng bảng `_alembic_tmp_<tên>` (cắt 50 ký tự), INSERT ... SELECT, xoá bảng cũ, đổi tên; nếu chép lỗi thì drop bảng tạm rồi raise lại, nên không để lại bảng nửa vời.
- Chế độ --sql không thể phản chiếu bảng, code ném CommandError giải thích phải truyền copy\_from với Table đầy đủ, nên giới hạn được nêu bằng thông báo hành động được.
- tests/test\_batch.py có 147 hàm test, tách lớp BatchApplyTest, BatchRoundTripTest, bản MySQL và PostgreSQL riêng, BatchNamingConventionTest và OfflineTest; ca biên gồm FK trỏ vào bảng, FK tự tham chiếu, ràng buộc CHECK không tên.

**Học được:**

- Tách quyết định có tạo lại bảng (auto/always/never) khỏi phần thực thi, để dialect tự trả lời khi nào bắt buộc.
- Quy trình chép bảng phải có đường lui: lỗi giữa chừng thì xoá bảng tạm, bảng gốc còn nguyên.
- Chỉ mục và ràng buộc được thu từ cả hai bảng rồi dựng lại sau khi đổi tên.
- Với thao tác chỉ chạy được khi có kết nối sống (phản chiếu), báo lỗi rõ cách thoát thay vì lỗi mơ hồ ở chế độ offline.

**Cách áp dụng:** Đọc BatchOperationsImpl.flush rồi ApplyBatchImpl.\_create trong batch.py, và requires\_recreate\_in\_batch ở ddl/sqlite.py. Bắt chước khi viết công cụ migration phải hỗ trợ SQLite hoặc bất kỳ kho không có ALTER COLUMN.

**Tránh/giới hạn:** Mã gắn chặt SQLAlchemy Table/MetaData, chỉ lấy ý tưởng. Chưa đọc hết ApplyBatchImpl.alter\_column và xử lý FK; chưa chạy test.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `alembic/operations/batch.py`, `alembic/ddl/sqlite.py`, `tests/test_batch.py`.

Nguồn ghim: [alembic/operations/batch.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/operations/batch.py>), [alembic/ddl/sqlite.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/alembic/ddl/sqlite.py>), [tests/test\_batch.py](<https://github.com/sqlalchemy/alembic/blob/a117ad8df66aa28458185caeb37f762dd7f66a35/tests/test_batch.py>).

## Kysely: Migrator khoá qua adapter dialect và các chốt kiểm thứ tự migration (8/10)

**Là khuôn chuẩn cho:** Khuôn chuẩn để trình chạy migration tách khoá và hỗ trợ DDL giao dịch ra adapter dialect, và từ chối trạng thái sổ không nhất quán.

[liên kết](https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/src/migration/migrator.ts) · `kysely-org/kysely` · license: MIT · ★ 14.439 (2026-12-18) · đọc mã tại `a4f4075e`

**Vì sao hay:**

- migrator.ts (1095 dòng): runWithLock gọi adapter.acquireMigrationLock rồi finally releaseMigrationLock; nếu dialect supportsTransactionalDdl và không disableTransactions thì bọc cả lượt trong db.transaction(), ngược lại chạy từng migration không giao dịch.
- postgres-adapter.ts (40 dòng) lấy khoá bằng một câu SQL: đặt lock\_timeout 60\*60\*1\_000 ms bằng set\_config rồi pg\_advisory\_lock, comment nêu rõ rằng khi chạy trong giao dịch người dùng tự chịu trách nhiệm đặt thời hạn khác.
- #getState chạy ensureNoMissingMigrations (lỗi 'corrupted migrations: previously executed migration ... is missing') và ensureMigrationsInOrder trừ khi allowUnorderedMigrations; thông báo thứ tự nêu rằng migration mới phải có tên xếp sau migration đã chạy cuối.
- Kết quả không ném ngoại lệ mà trả MigrationResultSet gồm error và results từng migration; truyền transaction vào Migrator mà dialect không hỗ trợ DDL giao dịch hoặc disableTransactions=true đều bị từ chối bằng thông báo riêng.

**Học được:**

- Đẩy phần khác biệt theo CSDL (khoá, hỗ trợ DDL giao dịch) vào adapter, lõi migrator không có if theo dialect.
- Kiểm hai bất biến của sổ: không migration đã chạy nào mất tệp, và thứ tự tên không được lệch (có cờ tắt tường minh).
- Trả kết quả có cấu trúc (từng migration Success/Error) để CLI hay CI in ra, thay vì chỉ ném lỗi.
- Đặt tên migration theo thứ tự chữ cái (tiền tố thời gian) vì kiểm thứ tự dựa vào sort tên.

**Cách áp dụng:** Đọc runMigrations/#getState trong migrator.ts rồi postgres-adapter.ts. Dùng khi thiết kế trình chạy migration cho thư viện truy vấn TypeScript.

**Tránh/giới hạn:** Khoá Postgres trong adapter không có thời hạn do người gọi truyền, một giờ cố định. Chưa đọc adapter MySQL/MSSQL; chưa chạy test. File AGENTS.md của repo là hướng dẫn riêng cho đóng góp, không phải phần học ở mẫu này.

Điểm: nổi tiếng 2/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/migration/migrator.ts`, `src/dialect/postgres/postgres-adapter.ts`.

Nguồn ghim: [src/migration/migrator.ts](<https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/src/migration/migrator.ts>), [src/dialect/postgres/postgres-adapter.ts](<https://github.com/kysely-org/kysely/blob/a4f4075ec9929010e1a705dd8e142a5ce931c1d9/src/dialect/postgres/postgres-adapter.ts>).
