<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Trò chơi và engine (3 mẫu)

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
