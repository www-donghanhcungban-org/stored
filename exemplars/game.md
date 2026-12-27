<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Trò chơi và engine (15 mẫu)

Mẫu dự án mẫu, kiến trúc ECS và ví dụ cho phát triển game. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Bevy: ecs_guide và cách đăng ký ví dụ (10/10)

**Là khuôn chuẩn cho:** Khuôn ví dụ hướng dẫn ECS chạy được, tự giải thích, mỗi ví dụ một khái niệm và có mục metadata trong Cargo.toml.

[liên kết](https://github.com/bevyengine/bevy/blob/2dd36e64b87b39adcb0282fd1cac282c1588819d/examples/ecs/ecs_guide.rs) · `bevyengine/bevy` · license: MIT OR Apache-2.0 (hai file LICENSE-MIT, LICENSE-APACHE; GitHub API ghi Apache-2.0) · ★ 50.575 (2026-12-18) · đọc mã tại `2dd36e64`

Hồ sơ đầy đủ trong kho: [bevyengine-bevy](../13-dev-stack-devops/README.md#anhkysuai-bevyengine-bevy).

**Vì sao hay:**

- examples/ecs/ecs\_guide.rs mở đầu bằng định nghĩa Component, Entity, Resource, System rồi dựng mini game gồm Player, Score, PlayerStreak, GameState, GameRules có chú thích từng bước.
- Minh hoạ thứ tự hệ thống: add\_systems(Startup/Update/Last), .chain(), before/after, SystemSet.
- fixed\_timestep.rs chỉ 40 dòng, một khái niệm: FixedUpdate với Time::<Fixed>::from\_seconds(0.5) đối lập Update.
- Cargo.toml đăng ký mỗi ví dụ bằng [[example]] với doc-scrape-examples = true và [package.metadata.example.<tên>] có name và description.

**Học được:**

- Mỗi ví dụ nhỏ một khái niệm, doc comment //! ở đầu file nêu mục đích.
- Ví dụ hướng dẫn chạy được, dùng chú thích để dạy từng dòng.
- Đăng ký ví dụ trong manifest kèm metadata để sinh trang danh mục.
- Tách logic thành component, resource, system; điều khiển thứ tự bằng chain/before/after.

**Cách áp dụng:** Đọc ecs\_guide.rs rồi fixed\_timestep.rs, sau đó đoạn [[example]] tương ứng trong Cargo.toml. Bắt chước khi viết thư mục ví dụ cho thư viện/engine để làm tài liệu sống.

**Tránh/giới hạn:** Chỉ đọc, chưa chạy. Hồ sơ Bevy đã có trong catalog (id bevyengine-bevy); mẫu này chỉ về thư mục examples/ecs. Bevy phát hành theo hai license (LICENSE-MIT và LICENSE-APACHE); đã đọc đầu LICENSE-MIT, chưa đọc Apache. Assets trong assets/ có nguồn và license riêng, không sao chép. API đổi nhanh giữa các bản, ví dụ chỉ đúng với SHA này.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE-MIT`, `examples/ecs/ecs_guide.rs`, `examples/ecs/fixed_timestep.rs`, `Cargo.toml`.

Nguồn ghim: [examples/ecs/ecs\_guide.rs](<https://github.com/bevyengine/bevy/blob/2dd36e64b87b39adcb0282fd1cac282c1588819d/examples/ecs/ecs_guide.rs>), [examples/ecs/fixed\_timestep.rs](<https://github.com/bevyengine/bevy/blob/2dd36e64b87b39adcb0282fd1cac282c1588819d/examples/ecs/fixed_timestep.rs>), [Cargo.toml](<https://github.com/bevyengine/bevy/blob/2dd36e64b87b39adcb0282fd1cac282c1588819d/Cargo.toml>), [LICENSE-MIT](<https://github.com/bevyengine/bevy/blob/2dd36e64b87b39adcb0282fd1cac282c1588819d/LICENSE-MIT>).

## raylib — CONVENTIONS.md (quy ước mã C và bố cục tài nguyên game) (10/10)

**Là khuôn chuẩn cho:** Khuôn quy ước đặt tên/định dạng cho thư viện C game dạy học, kèm cách chia thư mục tài nguyên theo thời điểm nạp.

[liên kết](https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/CONVENTIONS.md) · `raysan5/raylib` · license: Zlib (đọc LICENSE: phần mềm cung cấp nguyên trạng, cho phép dùng thương mại, không được nhận là tác giả gốc, bản sửa phải ghi chú) · ★ 36.020 (2026-12-18) · đọc mã tại `2b48faf0`

Hồ sơ đầy đủ trong kho: [raysan5-raylib](../06-ui-ux-design/README.md#anhkysuai-raysan5-raylib).

**Vì sao hay:**

- CONVENTIONS.md mở đầu bằng bảng một dòng cho mỗi phần tử mã (Defines, Macros, Variables, Struct, Functions...) với cột Convention và Example, nên agent tra được ngay không phải suy luận; ví dụ hàm TitleCase (InitWindow), biến lowerCase, hằng enum ALL\_CAPS.
- Quy ước thật sự được tuân thủ trong API công khai: src/raylib.h khai báo `RLAPI void InitWindow(int width, int height, const char *title);` và `LoadImageFromMemory`, đúng TitleCase cho hàm và lowerCase cho tham số như bảng nói.
- Luật có lý do viết ra, không chỉ liệt kê: không kiểm tra giá trị trả về của bộ cấp phát vì xác suất lỗi rất thấp, ai cần kiểm soát thì ghi đè macro cấp phát; so sánh con trỏ luôn viết đầy đủ `!= NULL`.
- Phần cuối quy định thư mục/tệp dùng snake\_case và gom tài nguyên theo nhóm nạp cùng lúc (ví dụ `resources/audio/fx/long_jump.wav`, `resources/screens/title/title.png`), kèm nguyên tắc tên tệp tự mô tả; CONTRIBUTING.md nêu triết lý chung là học bằng cách đọc mã và ví dụ.

**Học được:**

- Đặt quy ước thành bảng phần tử -> kiểu viết -> ví dụ, ngắn đến mức đọc một lần là áp dụng được.
- Ghi lý do cho các luật gây tranh cãi (không kiểm tra malloc, luôn khởi tạo biến, không dùng tab) để người đóng góp không phải đoán.
- Tách tài nguyên game theo ngữ cảnh sử dụng (audio/fx, screens/<màn>, characters, common) để nạp/giải phóng theo nhóm.
- Ghi rõ triết lý dự án (đơn giản, mỗi hàm là một mini-tutorial) ngay trong CONTRIBUTING để lọc đề xuất phình API.

**Cách áp dụng:** Đọc CONVENTIONS.md rồi mở src/raylib.h để thấy quy ước áp vào API thật. Bắt chước dạng bảng quy ước và quy tắc thư mục tài nguyên khi dựng file chỉ dẫn code/asset cho một dự án game C/C++ nhỏ.

**Tránh/giới hạn:** Không sao chép nguyên văn tài liệu và logo/tên raylib. Quy ước kiểu Pascal-case cho hàm C và không kiểm tra cấp phát là lựa chọn riêng của thư viện dạy học, không hợp mã an toàn bộ nhớ nghiêm ngặt.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `CONVENTIONS.md`, `CONTRIBUTING.md`, `src/raylib.h`.

Nguồn ghim: [CONVENTIONS.md](<https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/CONVENTIONS.md>), [CONTRIBUTING.md](<https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/CONTRIBUTING.md>), [src/raylib.h](<https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/src/raylib.h>).

## raylib — mẫu ví dụ một tệp (core_2d_camera.c) và bảng chỉ mục ví dụ (10/10)

**Là khuôn chuẩn cho:** Khuôn một ví dụ game C tự đủ trong một tệp: header có mức độ khó, vòng lặp Initialization/Update/Draw/De-Initialization, và bảng chỉ mục ví dụ theo module.

[liên kết](https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/examples/core/core_2d_camera.c) · `raysan5/raylib` · license: Zlib (mỗi ví dụ ghi 'unmodified zlib/libpng license') · ★ 36.020 (2026-12-18) · đọc mã tại `2b48faf0`

Hồ sơ đầy đủ trong kho: [raysan5-raylib](../06-ui-ux-design/README.md#anhkysuai-raysan5-raylib).

**Vì sao hay:**

- examples/core/core\_2d\_camera.c mở bằng khối chú thích cố định: tên module, `Example complexity rating: [★★☆☆] 2/4`, phiên bản tạo/cập nhật và dòng license zlib, nên người đọc biết độ khó và quyền dùng trước khi đọc mã.
- Mã chia đoạn đánh dấu bằng dòng chú thích: Initialization, `Main game loop`, Update, Draw, De-Initialization; kết thúc bằng `CloseWindow();`, tức vòng đời cửa sổ nằm trọn trong một hàm main dài khoảng 144 dòng.
- examples/README.md là bảng chỉ mục tự thống kê (`EXAMPLES COLLECTION [TOTAL: 223]`, `### category: core [49]`) với cột độ khó, phiên bản tạo, phiên bản cập nhật và tác giả cho từng ví dụ.
- examples/CMakeLists.txt gom ví dụ bằng `file(GLOB sources ${example_dir}/*.c)`, nên thêm một ví dụ là thêm một tệp .c theo tên `<module>_<tên>.c` không cần sửa danh sách build.

**Học được:**

- Mỗi ví dụ là một tệp tự đủ, tên theo mẫu <module>\_<chủ đề>, có ảnh chụp cạnh nó.
- Ghi độ khó, phiên bản và license ngay đầu tệp để agent/người học chọn đúng mức.
- Giữ khung vòng lặp game cố định (init -> while !WindowShouldClose -> update -> draw -> unload) làm xương sống mọi ví dụ.
- Có một bảng chỉ mục sinh/giữ đồng bộ với thư mục để tra theo module và mức độ.

**Cách áp dụng:** Đọc core\_2d\_camera.c cùng core\_2d\_camera\_platformer.c, sau đó examples/README.md. Bắt chước header và khung vòng lặp khi viết bộ ví dụ/spike cho thư viện game hoặc đồ án dạy lập trình game.

**Tránh/giới hạn:** Không chép logo, ảnh .png đi kèm hay tài nguyên trong resources/ (có license riêng từng tệp). Các ví dụ dùng nhiều hằng số cố định và số ma thuật, hợp cho dạy học hơn là cho mã sản phẩm.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `examples/core/core_2d_camera.c`, `examples/core/core_2d_camera_platformer.c`, `examples/README.md`, `examples/CMakeLists.txt`.

Nguồn ghim: [examples/core/core\_2d\_camera.c](<https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/examples/core/core_2d_camera.c>), [examples/core/core\_2d\_camera\_platformer.c](<https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/examples/core/core_2d_camera_platformer.c>), [examples/README.md](<https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/examples/README.md>), [examples/CMakeLists.txt](<https://github.com/raysan5/raylib/blob/2b48faf0e3e8aeea97e0e4c5df8b47b586baf49f/examples/CMakeLists.txt>).

## libGDX — ApplicationListener/Gdx và backend headless để test (10/10)

**Là khuôn chuẩn cho:** Khuôn trừu tượng hóa nền tảng cho game đa nền: một giao diện vòng đời, các hệ con truy cập tĩnh qua Gdx, và backend giả để chạy không đồ họa.

[liên kết](https://github.com/libgdx/libgdx/blob/3879c4e3d59ce0bb483fa0d4c1e751c6748daf73/gdx/src/com/badlogic/gdx/ApplicationListener.java) · `libgdx/libgdx` · license: Apache-2.0 (LICENSE là Apache 2.0; CC-LICENSE riêng cho một số tài nguyên) · ★ 25.628 (2026-12-18) · đọc mã tại `3879c4e3`

Hồ sơ đầy đủ trong kho: [libgdx-libgdx](../06-ui-ux-design/README.md#anhkysuai-libgdx-libgdx).

**Vì sao hay:**

- ApplicationListener.java chỉ có sáu hàm vòng đời (create, resize, render, pause, resume, dispose) và ghi rõ mọi hàm chạy ở luồng có OpenGL context, vòng đời theo Android activity và mô phỏng lại trên desktop.
- Gdx.java giữ các hệ con trong trường tĩnh công khai (`app`, `graphics`, `audio`, `input`, `files`, `net`, `gl`, `gl30`...); backend gán chúng lúc khởi động, nên mã game cùng một nguồn chạy trên LWJGL3, Android, GWT, iOS (thư mục backends có 7 backend).
- Game.java triển khai ApplicationListener và ủy quyền cho Screen; `setScreen` gọi hide() màn cũ, show() và resize() màn mới, và tài liệu nói rõ màn không tự dispose.
- backends/gdx-backend-headless/.../HeadlessApplication.java gán `Gdx.app = this` cùng MockGraphics/MockAudio/MockInput và chạy vòng render ở luồng riêng, cho phép test logic game không cần cửa sổ.

**Học được:**

- Tách vòng đời game thành một giao diện nhỏ độc lập nền tảng, mỗi backend tự gọi nó.
- Cho hệ con truy cập tập trung nhưng gán ở backend, để thay thế được khi test.
- Làm backend headless/mock để kiểm logic không cần GPU.
- Ghi rõ luật sở hữu tài nguyên (màn hình không tự dispose).

**Cách áp dụng:** Đọc ApplicationListener.java, Gdx.java, Game.java, rồi HeadlessApplication.java. Bắt chước khi thiết kế lớp nền tảng cho game/engine đa nền tảng hoặc tạo backend giả để test.

**Tránh/giới hạn:** Singleton tĩnh Gdx làm khó test song song và không hợp mã mới theo hướng tiêm phụ thuộc. Repo có CC-LICENSE riêng cho asset, không sao chép ảnh/âm thanh/logo. Chưa đọc các backend thật.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `gdx/src/com/badlogic/gdx/ApplicationListener.java`, `gdx/src/com/badlogic/gdx/Gdx.java`, `gdx/src/com/badlogic/gdx/Game.java`, `backends/gdx-backend-headless/src/com/badlogic/gdx/backends/headless/HeadlessApplication.java`.

Nguồn ghim: [gdx/src/com/badlogic/gdx/ApplicationListener.java](<https://github.com/libgdx/libgdx/blob/3879c4e3d59ce0bb483fa0d4c1e751c6748daf73/gdx/src/com/badlogic/gdx/ApplicationListener.java>), [gdx/src/com/badlogic/gdx/Gdx.java](<https://github.com/libgdx/libgdx/blob/3879c4e3d59ce0bb483fa0d4c1e751c6748daf73/gdx/src/com/badlogic/gdx/Gdx.java>), [gdx/src/com/badlogic/gdx/Game.java](<https://github.com/libgdx/libgdx/blob/3879c4e3d59ce0bb483fa0d4c1e751c6748daf73/gdx/src/com/badlogic/gdx/Game.java>), [backends/gdx-backend-headless/src/com/badlogic/gdx/backends/headless/HeadlessApplication.java](<https://github.com/libgdx/libgdx/blob/3879c4e3d59ce0bb483fa0d4c1e751c6748daf73/backends/gdx-backend-headless/src/com/badlogic/gdx/backends/headless/HeadlessApplication.java>).

## SDL3 — luật viết tài liệu API trong header (wikiheaders) (10/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu tham chiếu API C một nguồn: bình luận trong header đồng bộ hai chiều với wiki, có tag bắt buộc và quy tắc ngắn gọn.

[liên kết](https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/docs/README-documentation-rules.md) · `libsdl-org/SDL` · license: Zlib (LICENSE.txt) · ★ 17.230 (2026-12-18) · đọc mã tại `bc7c6421`

**Vì sao hay:**

- docs/README-documentation-rules.md (481 dòng) coi tài liệu là mã có bộ phân tích: tiêu đề 'Don't taunt wikiheaders', bình luận `/**` phải bắt đầu ở cột đầu, chỉ hỗ trợ tập tag nhỏ (`\param`, `\returns`, `\sa`, `\since`, `\threadsafety`, `\deprecated`).
- Header thật theo đúng luật: include/SDL3/SDL\_atomic.h có `\threadsafety` và `\since This function is available since SDL 3.2.0.` cho từng hàm; SDL\_audio.h dùng 'May be NULL.' cho tham số con trỏ được phép rỗng.
- Có luật cắt tỉa: không lặp tên kiểu trong \\param/\\returns, mỗi \\param/\\returns một câu, ví dụ mã đặt ở wiki (mục Code Examples) và được GitHub Actions biên dịch để bắt ví dụ hỏng.
- docs/README-contributing.md có mục 'Editing a function documentation' trỏ người đóng góp tới quy trình này.

**Học được:**

- Một nguồn sự thật cho tài liệu API: viết trong header, công cụ đồng bộ sang wiki/manpage.
- Cố định tập tag (summary, param, returns, since, threadsafety, deprecated) và thứ tự.
- Ghi 'since' và 'threadsafety' cho mọi hàm công khai để người dùng biết phiên bản và an toàn luồng.
- Biên dịch tự động các ví dụ mã trong tài liệu để chúng không mục.

**Cách áp dụng:** Đọc README-documentation-rules.md, đối chiếu với include/SDL3/SDL\_atomic.h và docs/README-contributing.md. Bắt chước khi dựng quy ước tài liệu API cho thư viện C/C++ hoặc SDK game có header công khai.

**Tránh/giới hạn:** Phụ thuộc script Perl riêng wikiheaders.pl, không có sẵn ở dự án khác. Chưa đọc script đó. AGENTS.md của SDL cấm đóng góp có AI, nên chỉ học khuôn, không gửi PR AI vào SDL.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/README-documentation-rules.md`, `docs/README-contributing.md`, `include/SDL3/SDL_atomic.h`, `include/SDL3/SDL_audio.h`.

Nguồn ghim: [docs/README-documentation-rules.md](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/docs/README-documentation-rules.md>), [docs/README-contributing.md](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/docs/README-contributing.md>), [include/SDL3/SDL\_atomic.h](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/include/SDL3/SDL_atomic.h>), [include/SDL3/SDL\_audio.h](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/include/SDL3/SDL_audio.h>).

## SDL3 — vòng đời ứng dụng bằng callback và khuôn example template.c (10/10)

**Là khuôn chuẩn cho:** Khuôn chia chương trình game thành bốn callback (khởi tạo, sự kiện, một frame, dọn dẹp) chạy được trên mọi nền tảng kể cả web.

[liên kết](https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/docs/README-main-functions.md) · `libsdl-org/SDL` · license: Zlib (LICENSE.txt: nguyên trạng, cho phép dùng thương mại, không được nhận là tác giả gốc); các ví dụ ghi public domain · ★ 17.230 (2026-12-18) · đọc mã tại `bc7c6421`

**Vì sao hay:**

- docs/README-main-functions.md mô tả bốn hàm SDL\_AppInit, SDL\_AppEvent, SDL\_AppIterate, SDL\_AppQuit và quy ước trả về SDL\_APP\_CONTINUE/SUCCESS/FAILURE; nói rõ không tự gọi SDL\_PollEvent mà để SDL quản lý.
- examples/README.md giải thích hai lý do dùng callback: chạy được ở web không cần #ifdef và tách chương trình thành bốn phần logic; examples/template.c là khuôn để copy với chú thích đặt trước mỗi callback.
- template.c khai báo `#define SDL_MAIN_USE_CALLBACKS 1`, dùng biến tĩnh window/renderer, kiểm tra từng lời gọi `SDL_Init` và `SDL_CreateWindowAndRenderer` rồi log lỗi và trả `SDL_APP_FAILURE`, đặt `SDL_SetRenderLogicalPresentation(... LETTERBOX)` cho độ phân giải logic 640x480.
- Template có placeholder `$WHAT_IT_DOES`, `CATEGORY/NAME` và ghi mã là public domain, nên người thêm ví dụ điền chỗ trống theo thể thức cố định.

**Học được:**

- Cắt vòng đời game thành init/event/iterate/quit thay vì tự viết main và vòng lặp chặn.
- Kiểm tra lỗi từng lời gọi khởi tạo và trả mã kết quả có nghĩa cho nền tảng.
- Dùng độ phân giải logic cố định với letterbox để mã không phụ thuộc kích thước cửa sổ.
- Làm tệp template.c có placeholder để mọi ví dụ cùng một khuôn.

**Cách áp dụng:** Đọc docs/README-main-functions.md, rồi examples/README.md và examples/template.c. Bắt chước khuôn callback cho game/demo SDL3 hoặc khi thiết kế API vòng lặp cần chạy cả web.

**Tránh/giới hạn:** Chỉ áp cho SDL3 (bản SDL2 không có SDL\_AppResult). AGENTS.md của SDL cấm dùng AI sinh mã/bình luận khi đóng góp, vì vậy đây chỉ là mẫu học để dùng ở dự án khác, không dùng cho PR vào SDL. Ví dụ ghi public domain nhưng phần còn lại là zlib.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/README-main-functions.md`, `examples/README.md`, `examples/template.c`, `AGENTS.md`.

Nguồn ghim: [docs/README-main-functions.md](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/docs/README-main-functions.md>), [examples/README.md](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/examples/README.md>), [examples/template.c](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/examples/template.c>), [AGENTS.md](<https://github.com/libsdl-org/SDL/blob/bc7c64216940c5ee76ac3664de43e0b229cefded/AGENTS.md>).

## EnTT — Crash Course ECS (docs/md/entity.md): quyết định thiết kế và đánh đổi (10/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu hướng dẫn thư viện ECS: mở bằng 'Design decisions' có đánh đổi rõ, rồi đi từ registry tới storage, view và group.

[liên kết](https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/docs/md/entity.md) · `skypjack/entt` · license: MIT (LICENSE: The MIT License, bản quyền Michele Caini) · ★ 13.331 (2026-12-18) · đọc mã tại `ace77430`

**Vì sao hay:**

- docs/md/entity.md (2444 dòng) có mục lục và mở bằng bốn quyết định thiết kế đặt tên cụ thể: 'Type-less and bitset-free', 'Build your own', 'Pay per use', 'All or nothing', mỗi mục giải thích đánh đổi bộ nhớ/hiệu năng.
- Tài liệu nêu giới hạn thật thay vì chỉ ca tụng: ở mục Pointer stability ghi pointer stability không tự động mà bật theo yêu cầu, và 'Groups are incompatible with stable storage and even refuse to compile'.
- Ví dụ mã đặt ngay sau mỗi khái niệm (`entt::registry registry;`) và đối chiếu với cách làm cũ dễ lỗi (`entt::registry<comp_0, ..., comp_n>`), nên người đọc thấy vì sao thiết kế khác.
- CONTRIBUTING.md yêu cầu thêm test để tránh hồi quy khi sửa lỗi, nối tài liệu với bộ test ở test/entt/entity.

**Học được:**

- Mở tài liệu bằng các quyết định thiết kế và đánh đổi trước khi vào API.
- Nêu rõ hành vi 'không hỗ trợ' và lỗi biên dịch có chủ đích.
- Tách khái niệm theo cấp: registry/entity/component -> storage -> view/group -> runtime.
- Mỗi tính năng tùy chọn (mixin tín hiệu) giải thích cách tắt để trả giá theo dùng.

**Cách áp dụng:** Đọc phần Design decisions và Pointer stability của docs/md/entity.md, rồi CONTRIBUTING.md. Bắt chước khi viết tài liệu cho engine/thư viện ECS hay container dữ liệu game có nhiều lựa chọn đánh đổi.

**Tránh/giới hạn:** Tài liệu dài hơn 2000 dòng một tệp, khó đọc trọn; chỉ đọc các mục cần. Văn phong có thẻ <br/> HTML lẫn Markdown. Không chép nguyên văn.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/md/entity.md`, `CONTRIBUTING.md`, `src/entt/config/config.h`.

Nguồn ghim: [docs/md/entity.md](<https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/docs/md/entity.md>), [CONTRIBUTING.md](<https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/CONTRIBUTING.md>), [src/entt/config/config.h](<https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/src/entt/config/config.h>).

## EnTT — test cái chết (death test) cho assert và macro ENTT_ASSERT (10/10)

**Là khuôn chuẩn cho:** Khuôn test thư viện C++ cho tiền điều kiện: assert có thể tắt, test chết chỉ chạy ở bản debug, phủ mọi chính sách xóa.

[liên kết](https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/test/entt/entity/sparse_set.cpp) · `skypjack/entt` · license: MIT (LICENSE) · ★ 13.331 (2026-12-18) · đọc mã tại `ace77430`

**Vì sao hay:**

- src/entt/config/config.h cho `ENTT_ASSERT(condition, msg)` mặc định là `assert(((condition) && (msg)))` và biến thành `(void(0))` khi định nghĩa ENTT\_DISABLE\_ASSERT, nên thông điệp lỗi đi kèm điều kiện và người dùng tắt/ghi đè được.
- test/common/config.h định nghĩa `ENTT_DEBUG_TYPED_TEST` chuyển thành `TYPED_TEST(Case, DISABLED_##Test)` khi NDEBUG, tức test chết tự tắt ở bản release thay vì làm hỏng CI.
- test/entt/entity/sparse\_set.cpp ghép test thường (`TYPED_TEST(SparseSet, Indexing)`) với test chết cùng tên (`ENTT_DEBUG_TYPED_TEST(SparseSetDeathTest, Index)` dùng `ASSERT_DEATH`), và lặp qua cả ba chính sách xóa swap\_and\_pop/in\_place/swap\_only bằng switch, ca không chết gọi `SUCCEED()`.
- Cấu trúc test phản chiếu mã: test/entt/entity có một tệp cho mỗi thành phần (registry.cpp ~2681 dòng, sparse\_set.cpp ~2293 dòng) và BUILD.bazel liệt kê danh sách có chú thích `buildifier: keep sorted`.

**Học được:**

- Viết tiền điều kiện bằng macro assert có thông điệp và tắt được, rồi test từng tiền điều kiện bằng death test.
- Bọc death test trong macro tự vô hiệu ở build release.
- Với mọi biến thể chính sách/kiểu, dùng typed test và duyệt hết biến thể trong thân test.
- Mỗi thành phần một tệp test, danh sách test giữ sắp xếp trong file build.

**Cách áp dụng:** Đọc test/common/config.h, rồi test/entt/entity/sparse\_set.cpp quanh các test SparseSetDeathTest, đối chiếu ENTT\_ASSERT trong config.h. Bắt chước cho thư viện C++ cấu trúc dữ liệu/ECS cho game cần kiểm tra lạm dụng API.

**Tránh/giới hạn:** Test chết chỉ có ý nghĩa với build có assert bật. Phụ thuộc GoogleTest. Kích thước tệp test rất lớn, không học bằng cách chép. Chưa chạy test.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `test/common/config.h`, `test/entt/entity/sparse_set.cpp`, `src/entt/config/config.h`, `test/entt/entity/BUILD.bazel`.

Nguồn ghim: [test/common/config.h](<https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/test/common/config.h>), [test/entt/entity/sparse\_set.cpp](<https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/test/entt/entity/sparse_set.cpp>), [src/entt/config/config.h](<https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/src/entt/config/config.h>), [test/entt/entity/BUILD.bazel](<https://github.com/skypjack/entt/blob/ace774301958a876175cf65e6987f8c9a922788a/test/entt/entity/BUILD.bazel>).

## Phaser: kiến trúc plugin Global/CoreScene/DefaultScene và vòng đời ScenePlugin (9/10)

**Là khuôn chuẩn cho:** Khuôn engine game mở rộng bằng plugin ba tầng (toàn game, lõi mỗi scene, mặc định mỗi scene) với vòng đời gắn vào sự kiện scene.

[liên kết](https://github.com/phaserjs/phaser/blob/f23171b8caf432b53c2600fe4bfdb40a608ea08e/src/plugins/DefaultPlugins.js) · `phaserjs/phaser` · license: MIT (LICENSE.md đọc thật, bản quyền 2026 Richard Davey, Phaser Studio Inc.) · ★ 41.090 (2026-12-18) · đọc mã tại `f23171b8`

Hồ sơ đầy đủ trong kho: [phaserjs-phaser](../06-ui-ux-design/README.md#anhkysuai-phaserjs-phaser).

**Vì sao hay:**

- DefaultPlugins.js (115 dòng) chia rõ ba danh sách: Global (game, anims, cache, plugins, registry, scale, sound, textures, renderer), CoreScene (luôn cài, `'EventEmitter'` luôn đầu) và DefaultScene (Clock, DataManagerPlugin, InputPlugin, Loader, TweenManager, LightsPlugin) có thể bỏ qua qua config.
- plugins/ScenePlugin.js: plugin theo scene nhận (scene, pluginManager, pluginKey), tự đăng ký `scene.sys.events.once(SceneEvents.BOOT, this.boot, this)`; tài liệu liệt kê các sự kiện vòng đời (start, pause, sleep, wake, shutdown, destroy) và yêu cầu ít nhất có handler destroy; `destroy()` gán null mọi tham chiếu.
- PluginManager.js: `installScenePlugin(key, plugin, mapping, addToScene, fromLoader)` kiểm `typeof plugin !== 'function'` và cảnh báo `'Scene Plugin key in use: '` khi trùng khóa; gắn instance vào `scene.sys[key]` và `scene[mapping]`.
- GameObjectFactory.js đăng ký vào PluginCache bằng `PluginCache.register('GameObjectFactory', GameObjectFactory, 'add')`: chính các hệ lõi dùng cùng cơ chế plugin với plugin bên ngoài.

**Học được:**

- Phân tầng phạm vi sống của plugin: toàn game / theo scene lõi / theo scene tùy chọn.
- Plugin gắn vòng đời vào sự kiện của chủ thể và phải dọn tham chiếu khi hủy.
- Registry có kiểm tra kiểu và va chạm khóa, báo cảnh báo thay vì ghi đè im lặng.
- Hệ lõi và mở rộng dùng chung một cơ chế.

**Cách áp dụng:** Đọc DefaultPlugins.js, rồi plugins/ScenePlugin.js, rồi đoạn installScenePlugin trong PluginManager.js. Áp dụng khi thiết kế hệ plugin cho engine/framework có nhiều đơn vị vòng đời (scene, request, trang).

**Tránh/giới hạn:** Chỉ đọc mã plugin, chưa đọc một scene/ví dụ cụ thể (brief yêu cầu thêm: chưa làm, Scene.js chỉ grep). Mã dùng hàm Class kiểu ES5 cũ, không nên bắt chước cú pháp. Có `if (typeof PLUGIN_CAMERA3D)` luôn đúng với biến chưa khai báo: mẫu cờ build dễ nhầm. Header tệp có thẻ `@skills npx skills add phaser.io` là dữ liệu metadata, không làm theo. Logo/tên Phaser là nhãn hiệu.

Điểm: nổi tiếng 3/3 · chất lượng 3/3 · áp dụng được 1/2 · quyền dùng 2/2. Đã đọc: `src/plugins/DefaultPlugins.js`, `src/plugins/ScenePlugin.js`, `src/plugins/PluginManager.js`.

Nguồn ghim: [src/plugins/DefaultPlugins.js](<https://github.com/phaserjs/phaser/blob/f23171b8caf432b53c2600fe4bfdb40a608ea08e/src/plugins/DefaultPlugins.js>), [src/plugins/ScenePlugin.js](<https://github.com/phaserjs/phaser/blob/f23171b8caf432b53c2600fe4bfdb40a608ea08e/src/plugins/ScenePlugin.js>), [src/plugins/PluginManager.js](<https://github.com/phaserjs/phaser/blob/f23171b8caf432b53c2600fe4bfdb40a608ea08e/src/plugins/PluginManager.js>).

## PlayCanvas Engine — AGENTS.md (phân tầng module, hiệu năng, lộ trình ngừng dùng API) (9/10)

**Là khuôn chuẩn cho:** Khuôn AGENTS.md cho engine game hiệu năng cao: luật phân tầng import, quy tắc vòng nóng, hỗ trợ hai backend đồ họa và quy trình deprecate/removed.

[liên kết](https://github.com/playcanvas/engine/blob/02f355152a79ec95c50d1f9e6c80790df963746d/AGENTS.md) · `playcanvas/engine` · license: MIT (LICENSE: Copyright PlayCanvas Ltd.) · ★ 17.518 (2026-12-18) · đọc mã tại `02f35515`

**Vì sao hay:**

- AGENTS.md khai tầng phụ thuộc cứng `core → platform → scene → framework`, cấm tầng thấp import tầng cao, ghi thẳng ngoại lệ duy nhất đã biết (CameraComponent) và 'Do not introduce new exceptions'.
- Luật hiệu năng giới hạn trong 'hot paths' (mỗi frame/draw call): tránh cấp phát, dùng typed array, không try/catch, không dựng chuỗi hay closure trong vòng lặp; ngoài đó ưu tiên mã rõ ràng, nên agent không tối ưu bừa.
- Yêu cầu hỗ trợ hai backend: giữ cả GLSL và WGSL ở `src/scene/shader-lib/glsl/` và `wgsl/`, thêm stub vào NullGraphicsDevice khi thêm API GraphicsDevice; file src/platform/graphics/null/null-graphics-device.js có lớp này thật.
- Quy trình API: deprecated vẫn chạy nhưng gọi `Debug.deprecated()`, removed giữ stub gọi `Debug.removed()`; src/core/debug.js cài hai hàm tĩnh này và chỉ cảnh báo mỗi thông điệp một lần (`_loggedMessages`).

**Học được:**

- Viết luật kiến trúc thành sơ đồ một chiều kèm ngoại lệ đã biết và cấm thêm ngoại lệ.
- Nói rõ luật hiệu năng áp dụng ở đâu để tránh tối ưu sớm.
- Với API bị gỡ, giữ stub báo lỗi có tên thay thế thay vì để mã cũ chạy im lặng.
- Ghi quy tắc ví dụ/script: enum thuộc tính dùng chuỗi đọc được, không dùng hằng số nội bộ.

**Cách áp dụng:** Đọc AGENTS.md rồi src/core/debug.js và null-graphics-device.js để thấy luật đã hiện thực. Bắt chước mục phân tầng, hot path và deprecate/removed cho engine hoặc thư viện đồ họa/game có nhiều người dùng.

**Tránh/giới hạn:** Luật không dùng try/catch và đặc thù GLSL/WGSL chỉ hợp engine này. Không sao chép logo, tên PlayCanvas hay asset ví dụ. Chưa đọc các mục Commit/PR chi tiết.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `src/core/debug.js`, `src/platform/graphics/null/null-graphics-device.js`, `package.json`.

Nguồn ghim: [AGENTS.md](<https://github.com/playcanvas/engine/blob/02f355152a79ec95c50d1f9e6c80790df963746d/AGENTS.md>), [src/core/debug.js](<https://github.com/playcanvas/engine/blob/02f355152a79ec95c50d1f9e6c80790df963746d/src/core/debug.js>), [src/platform/graphics/null/null-graphics-device.js](<https://github.com/playcanvas/engine/blob/02f355152a79ec95c50d1f9e6c80790df963746d/src/platform/graphics/null/null-graphics-device.js>), [package.json](<https://github.com/playcanvas/engine/blob/02f355152a79ec95c50d1f9e6c80790df963746d/package.json>).

## Godot demo projects: bộ điều khiển nhân vật 2D platformer (9/10)

**Là khuôn chuẩn cho:** Khuôn script nhân vật platformer bằng GDScript có kiểu tường minh, hằng số tinh chỉnh, nhảy đôi và hỗ trợ chia màn hình.

[liên kết](https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/platformer/player/player.gd) · `godotengine/godot-demo-projects` · license: MIT (LICENSE.md: Copyright 2014-present Godot Engine contributors; asset có license riêng) · ★ 9.988 (2026-12-18) · đọc mã tại `64e8cd6d`

**Vì sao hay:**

- 2d/platformer/player/player.gd: hằng WALK\_SPEED, ACCELERATION\_SPEED, JUMP\_VELOCITY = -725.0, TERMINAL\_VELOCITY đặt tên và đặt đầu file; mọi biến và hàm có kiểu (delta: float, -> String).
- Cảm giác nhảy: thả phím sớm thì nhân vận tốc dọc 0.6, nhảy đôi chỉ một lần mỗi lần chạm đất (cờ \_double\_jump\_charged).
- @export var action\_suffix cho phép nhiều người chơi dùng cùng script với tên action khác nhau trong chế độ chia màn hình.
- Chọn animation bằng hàm riêng get\_new\_animation(is\_shooting) tách khỏi vật lý; hàm trả chuỗi tên.
- README.md của demo nêu tính năng, ngôn ngữ (GDScript), renderer (Compatibility) và trỏ tới scene nên mở; CONTRIBUTING.md trỏ tới luật demo ở tài liệu đóng góp Godot.

**Học được:**

- Đưa hằng số tinh chỉnh lên đầu file với tên rõ nghĩa.
- Dùng @onready kèm ép kiểu (as RayCast2D) và @export cho cấu hình theo thực thể.
- Tách logic vật lý/di chuyển khỏi chọn animation.
- Mỗi demo có README chuẩn (tính năng, ngôn ngữ, renderer) và độc lập.

**Cách áp dụng:** Đọc player.gd, README.md rồi CONTRIBUTING.md. Bắt chước khi viết bộ điều khiển nhân vật 2D hoặc một repo demo cho engine.

**Tránh/giới hạn:** Chỉ đọc, chưa mở trong Godot. Âm nhạc 'Pompy' (madbr), font Kenney, sprite và asset khác có nguồn/license riêng, không sao chép. Mã dùng get\_gravity() và API của Godot 4.x, có thể đổi giữa các bản. Chưa đọc scene .tscn.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `CONTRIBUTING.md`, `2d/platformer/README.md`, `2d/platformer/player/player.gd`.

Nguồn ghim: [2d/platformer/player/player.gd](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/platformer/player/player.gd>), [2d/platformer/README.md](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/2d/platformer/README.md>), [CONTRIBUTING.md](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/CONTRIBUTING.md>), [LICENSE.md](<https://github.com/godotengine/godot-demo-projects/blob/64e8cd6dd1495acf1dfa1461d632b9b18abeab0e/LICENSE.md>).

## Flecs — 'Designing with Flecs' và cây ví dụ C/C++ theo chủ đề (9/10)

**Là khuôn chuẩn cho:** Khuôn hướng dẫn thiết kế game bằng ECS: lời khuyên có lý do (cỡ component, loại query, pha pipeline) cộng bộ ví dụ nhỏ theo chủ đề.

[liên kết](https://github.com/SanderMertens/flecs/blob/3f1850fc6fa8e1b94bb79d5822c7307a1f83704e/docs/DesignWithFlecs.md) · `SanderMertens/flecs` · license: MIT (LICENSE: MIT License, kèm 'Portions Copyright Meta Platforms, Inc.') · ★ 8.906 (2026-12-18) · đọc mã tại `3f1850fc`

**Vì sao hay:**

- docs/DesignWithFlecs.md (203 dòng) tự nhận là ý kiến riêng và nói rõ không phải tài liệu tính năng, rồi chia mục Entities, Components, Queries, Systems, Phases and Pipelines, Modules, Relationships.
- Lời khuyên đi kèm lý do đánh số: component nhỏ và nguyên tử vì bốn lý do (overhead query nhỏ do có cache, cache CPU, ít refactor, tái dùng); cảnh báo cụ thể 'Make sure to not repeatedly create and destroy cached queries!'.
- Phân biệt query có cache và không cache (đắt khi tạo, rẻ khi lặp so với ngược lại) và nói system không tạo được query có cache bên trong.
- examples/ có hơn 90 ví dụ C và hơn 100 ví dụ C++ theo thư mục chủ đề (entities, queries, systems, observers, prefabs, relationships...), mỗi ví dụ một thư mục có src/main.c; hello\_world dùng `ECS_SYSTEM(world, Move, EcsOnUpdate, Position, Velocity)` và `ecs_progress`.

**Học được:**

- Viết hướng dẫn thiết kế riêng, tách khỏi tài liệu tính năng, và gắn lý do vào từng lời khuyên.
- Thiết kế component nhỏ, nguyên tử để tăng tái dùng và giảm refactor.
- Chọn query có cache cho vòng lặp lặp lại, không cache cho truy vấn tạm.
- Tổ chức ví dụ theo chủ đề, mỗi ví dụ một thư mục tối thiểu, cùng bản C và C++.

**Cách áp dụng:** Đọc docs/DesignWithFlecs.md, rồi examples/README.md và examples/c/hello\_world/src/main.c. Bắt chước khuôn lời khuyên có lý do và cây ví dụ khi viết hướng dẫn thiết kế gameplay trên một khung ECS hoặc khung dữ liệu.

**Tránh/giới hạn:** Tác giả nhấn mạnh đây là quan điểm riêng, không phải 'cách duy nhất'. LICENSE có thêm phần bản quyền Meta (đọc trong tệp), API probe ghi NOASSERTION nhưng tệp là MIT. Chưa đọc docs/Quickstart.md (2536 dòng).

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `docs/DesignWithFlecs.md`, `examples/README.md`, `examples/c/hello_world/src/main.c`, `LICENSE`.

Nguồn ghim: [docs/DesignWithFlecs.md](<https://github.com/SanderMertens/flecs/blob/3f1850fc6fa8e1b94bb79d5822c7307a1f83704e/docs/DesignWithFlecs.md>), [examples/README.md](<https://github.com/SanderMertens/flecs/blob/3f1850fc6fa8e1b94bb79d5822c7307a1f83704e/examples/README.md>), [examples/c/hello\_world/src/main.c](<https://github.com/SanderMertens/flecs/blob/3f1850fc6fa8e1b94bb79d5822c7307a1f83704e/examples/c/hello_world/src/main.c>), [LICENSE](<https://github.com/SanderMertens/flecs/blob/3f1850fc6fa8e1b94bb79d5822c7307a1f83704e/LICENSE>).

## melonJS — AGENTS.md cho agent làm việc trong repo engine game (9/10)

**Là khuôn chuẩn cho:** Khuôn AGENTS.md cho monorepo engine game: buộc đọc skill trước khi viết mã, bảng gói, lệnh thật, và luật 'skill là một phần của thay đổi'.

[liên kết](https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/AGENTS.md) · `melonjs/melonJS` · license: MIT (LICENSE.md: The MIT License, bản quyền Olivier Biot/AltByte) · ★ 6.562 (2026-12-18) · đọc mã tại `6279d051`

**Vì sao hay:**

- AGENTS.md buộc đọc router `packages/melonjs/skills/melonjs/SKILL.md` trước khi viết ví dụ/plugin/test, và liệt kê những thứ không được tự viết lại (ParticleEmitter, Tween, TextureAtlas, ShaderEffect, UI widget...), vì ví dụ viết lại chúng sẽ dạy sai.
- Có bảng các gói của workspace pnpm (engine, examples, các plugin, 3 adapter vật lý, create-melonjs) và khối lệnh thật (`pnpm build`, `pnpm test`, `pnpm lint`, `pnpm doc`), nên agent không phải dò package.json.
- Luật liên kết mã với tài liệu: 'Skills are part of the change' — đổi API thì cập nhật skill cùng thay đổi và giữ description trong 1024 ký tự; changelog mỗi gói có mục `_unreleased_`.
- skills/AGENTS.md là bản mẫu riêng cho game dùng melonJS (khác với AGENTS.md của repo engine) và nói rõ chép bằng `cp` vào gốc dự án, tách đối tượng đọc hai loại.

**Học được:**

- Tách hai AGENTS.md theo đối tượng: một cho người sửa engine, một mẫu để game dùng engine chép đi.
- Ép agent đọc tài liệu định tuyến (router skill) trước khi chạm API, kèm danh sách 'đừng tự viết lại'.
- Ghi quy trình phát hành (PR nhỏ đổi version, workflow publish chạy tay có dry run, provenance) để agent không tự phát hành.
- Biến tài liệu cho agent thành artefact có kiểm: lint giới hạn description, build chặn ví dụ thiếu ảnh chụp.

**Cách áp dụng:** Đọc AGENTS.md rồi skills/AGENTS.md. Bắt chước cấu trúc (đọc-trước, bảng gói, lệnh, quy ước, nhánh/PR/phát hành) cho AGENTS.md của một engine hoặc monorepo game/thư viện đồ họa.

**Tránh/giới hạn:** Tên lệnh pnpm, đường dẫn gói và giới hạn 1024 ký tự là của melonJS, không chép nguyên. Phần 'chỉ mở PR khi được yêu cầu' phụ thuộc quy trình của họ.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `AGENTS.md`, `CLAUDE.md`, `packages/melonjs/skills/AGENTS.md`, `packages/melonjs/skills/melonjs/SKILL.md`.

Nguồn ghim: [AGENTS.md](<https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/AGENTS.md>), [CLAUDE.md](<https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/CLAUDE.md>), [packages/melonjs/skills/AGENTS.md](<https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/packages/melonjs/skills/AGENTS.md>), [packages/melonjs/skills/melonjs/SKILL.md](<https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/packages/melonjs/skills/melonjs/SKILL.md>).

## melonJS — bộ 28 skill định tuyến kèm bảng 'triệu chứng → nguyên nhân' (9/10)

**Là khuôn chuẩn cho:** Khuôn tài liệu agent cho một engine game: một skill router chọn đúng skill chuyên đề, mỗi skill kết thúc bằng bảng triệu chứng-nguyên nhân.

[liên kết](https://github.com/melonjs/melonJS/tree/6279d05112db5a219601ac8424dcea8af2f5db6c/packages/melonjs/skills) · `melonjs/melonJS` · license: MIT (LICENSE.md; frontmatter skill ghi license: MIT) · ★ 6.562 (2026-12-18) · đọc mã tại `6279d051`

**Vì sao hay:**

- skills/melonjs/SKILL.md là router: frontmatter có name/description/license, mục 'What melonJS is the right engine for' kèm danh sách 'Not the tool when' (không có trình soạn cảnh, không có mạng, 3D không thực tế), nên agent biết khi nào đừng dùng engine.
- Thư mục skills có 28 skill theo chủ đề (events, physics, tilemaps, audio, input, performance, 3d, deployment...); router dặn đọc `melonjs-3d` trước vì quy ước tọa độ ngược OpenGL, và `melonjs-20-migration` vì tài liệu cũ lỗi thời.
- melonjs-events/SKILL.md kết bằng `## Symptom → cause` dạng bảng (ví dụ lỗi vì dùng `removeChildNow()` trong callback va chạm, handler còn bắn sau khi gỡ do tham chiếu hàm khác), rồi `## Related skills`.
- Skill có mục bảo vệ chống lỗi thời điểm (guard callback khi dỡ stage bằng `state.isCurrent`), tức ghi các bẫy vòng đời thật thay vì chỉ liệt kê API.

**Học được:**

- Làm một skill router ở đầu: nêu phù hợp/không phù hợp, rồi chỉ sang skill chuyên đề.
- Kết mỗi skill bằng bảng triệu chứng -> nguyên nhân để agent gỡ lỗi từ biểu hiện.
- Ghi mục 'Prefer built-in features' để chặn việc tự viết lại thứ engine đã có.
- Ghi rõ nơi tài liệu cũ gây hại (migration) và quy ước ngược trực giác (3D).

**Cách áp dụng:** Đọc skills/melonjs/SKILL.md rồi melonjs-events/SKILL.md. Bắt chước cấu trúc router + chuyên đề + bảng triệu chứng khi viết bộ skill cho một engine/framework game hay SDK nào có nhiều bẫy vòng đời.

**Tránh/giới hạn:** Nội dung API và số liệu (345 kB gzip, phiên bản 20.x) chỉ đúng cho melonJS tại SHA đã đọc. Không sao chép nguyên văn skill. Chưa đọc hết 28 skill, chỉ router và events.

Điểm: nổi tiếng 2/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `packages/melonjs/skills/melonjs/SKILL.md`, `packages/melonjs/skills/melonjs-events/SKILL.md`, `packages/melonjs/skills/AGENTS.md`.

Nguồn ghim: [packages/melonjs/skills/melonjs/SKILL.md](<https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/packages/melonjs/skills/melonjs/SKILL.md>), [packages/melonjs/skills/melonjs-events/SKILL.md](<https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/packages/melonjs/skills/melonjs-events/SKILL.md>), [packages/melonjs/skills/AGENTS.md](<https://github.com/melonjs/melonJS/blob/6279d05112db5a219601ac8424dcea8af2f5db6c/packages/melonjs/skills/AGENTS.md>).

## KAPLAY — khuôn component (id/require/add/serialize) và test tích hợp bằng Playwright (8/10)

**Là khuôn chuẩn cho:** Khuôn viết một component game 2D bằng hàm tạo trả về đối tượng khai báo phụ thuộc và tuần tự hóa, kèm test chạy trong trình duyệt.

[liên kết](https://github.com/kaplayjs/kaplay/blob/a46f6bd5fba2a53aa28178e1643dfc53c9a0e2da/src/ecs/components/misc/lifespan.ts) · `kaplayjs/kaplay` · license: MIT (LICENSE: MIT License, bản quyền KAPLAY Team) · ★ 1.862 (2026-12-18) · đọc mã tại `a46f6bd5`

**Vì sao hay:**

- src/ecs/components/misc/lifespan.ts: hàm `lifespan(time, opt)` kiểm tra tham số (`throw new Error("lifespan() requires time")`), trả đối tượng có `id`, `require: ["opacity"]`, `add()` và `serialize()`; kiểu Comp/Opt/Serialized tách riêng và gắn `@group Components`, `@subgroup` cho JSDoc.
- Phụ thuộc giữa component được khai báo (body.ts có `require: ["pos"]`) và có test kiểm: tests/integration/components/missingComps.spec.ts thêm `k.body()` không có `pos()` rồi mong lỗi khớp /requires/.
- Mỗi component có hàm factory khôi phục từ dữ liệu tuần tự (`lifespanFactory`) đăng ký trong src/core/engine.ts bằng `registerPrefabFactory("lifespan", lifespanFactory)`.
- CONTRIBUTING.md quy định commit theo conventional commits (không dùng scope), `npm run check` (tsc) và `npm run fmt` trước commit; playwright.config.ts chạy test ở Chromium song song.

**Học được:**

- Component là hàm trả đối tượng khai báo: id, require, add, serialize.
- Khai báo phụ thuộc component và có test xác nhận lỗi rõ ràng khi thiếu.
- Cặp serialize/factory cho mọi component để lưu và dựng lại đối tượng.
- Test thư viện game bằng trình duyệt thật: nạp bản build rồi chạy trong page.evaluate.

**Cách áp dụng:** Đọc lifespan.ts, đối chiếu engine.ts (đăng ký factory) và missingComps.spec.ts, sau đó CONTRIBUTING.md. Bắt chước khuôn component/serialize/test khi viết plugin hay thư viện game 2D theo mô hình thực thể-thành phần.

**Tránh/giới hạn:** Chưa chạy test. Đăng ký factory tập trung ở engine.ts là điểm phải nhớ khi thêm component. Không sao chép tên KAPLAY, linh vật hay asset ảnh trong repo.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `src/ecs/components/misc/lifespan.ts`, `src/core/engine.ts`, `tests/integration/components/missingComps.spec.ts`, `CONTRIBUTING.md`, `playwright.config.ts`.

Nguồn ghim: [src/ecs/components/misc/lifespan.ts](<https://github.com/kaplayjs/kaplay/blob/a46f6bd5fba2a53aa28178e1643dfc53c9a0e2da/src/ecs/components/misc/lifespan.ts>), [src/core/engine.ts](<https://github.com/kaplayjs/kaplay/blob/a46f6bd5fba2a53aa28178e1643dfc53c9a0e2da/src/core/engine.ts>), [tests/integration/components/missingComps.spec.ts](<https://github.com/kaplayjs/kaplay/blob/a46f6bd5fba2a53aa28178e1643dfc53c9a0e2da/tests/integration/components/missingComps.spec.ts>), [CONTRIBUTING.md](<https://github.com/kaplayjs/kaplay/blob/a46f6bd5fba2a53aa28178e1643dfc53c9a0e2da/CONTRIBUTING.md>), [playwright.config.ts](<https://github.com/kaplayjs/kaplay/blob/a46f6bd5fba2a53aa28178e1643dfc53c9a0e2da/playwright.config.ts>).
