<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Tiền mã hoá, web3 (3 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Loot: trang web dự án NFT on-chain, nền tối chữ serif, nav neo và ví Web3Modal (8/10)

**Là khuôn chuẩn cho:** khuôn website dự án web3 dạng cộng đồng/tài nguyên: hero một câu, thanh điều hướng neo dính, thẻ dự án hệ sinh thái, FAQ, trang xây dựng và tài nguyên

[liên kết](https://github.com/lootproject/website) · `lootproject/website` · license: MIT · ★ 410 (2026-12-18) · đọc mã tại `4333f1e8`

**Vì sao hay:**

- tailwind.config.js đặt phông display 'EB Garamond' (serif) và body 'Inconsolata' (mono), thang xám tuỳ biến 100-1000 và minHeight theo vh; global.scss nền hsl(0 0% 10%) chữ trắng — bản sắc trầm, ít màu.
- pages/index.tsx: hero căn giữa với tiêu đề + một câu mô tả + hàng nút biểu tượng (exchange, OpenSea, Twitter, Discord), rồi thanh sticky top-0 bg-black với liên kết neo Get Loot / Gear Up / Character / Quests tới các chương.
- Dữ liệu dự án tách khỏi giao diện: utils/projects.tsx, utils/newLists.ts gom các nhóm (whatToGet, gearUp, getYourCharacter...) và components/Card.tsx render thẻ rounded-3xl có hover -translate-y-2, ảnh, liên kết Discord/Twitter/Globe/GitHub.
- hooks/useWalletContext.tsx dựng context ví bằng ethers + Web3Modal (cacheProvider, nhánh WalletConnect ghi chú chờ khoá API); hooks/useSyntheticLoot.tsx gọi hợp đồng tokenURI, giải base64 ra SVG để hiển thị.
- components/Head.tsx điền đủ meta mô tả, Open Graph và Twitter card.

**Học được:**

- Phong cách trầm: nền tối, serif cho tiêu đề, mono cho thân, ít màu, tin vào chữ.
- Tách danh mục dự án thành dữ liệu rồi lặp bằng một Card.
- Bọc ví bằng một context riêng, chỉ bật nhà cung cấp khi có khoá.
- Hiển thị tài sản on-chain bằng cách đọc tokenURI và giải mã ngay tại trình duyệt.

**Cách áp dụng:** Đọc tailwind.config.js, pages/index.tsx, components/Card.tsx, hooks/useWalletContext.tsx và hooks/useSyntheticLoot.tsx. Áp cho trang giới thiệu dự án web3, cộng đồng DAO, bộ sưu tập NFT hoặc trang tài nguyên cho nhà phát triển.

**Tránh/giới hạn:** Tên, thương hiệu và logo Loot, ảnh, văn bản mô tả và địa chỉ hợp đồng trong mã là của dự án: không sao chép. Stack cũ (cấu hình Tailwind kiểu cũ có purge, web3modal, ethers, @walletconnect/web3-provider). Repo có tệp .env được commit, chưa mở.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `tailwind.config.js`, `styles/global.scss`, `pages/index.tsx`, `components/Card.tsx`, `components/Head.tsx`, `hooks/useWalletContext.tsx`, `hooks/useSyntheticLoot.tsx`, `utils/newLists.ts`.

Nguồn ghim: [LICENSE.md](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/LICENSE.md>), [tailwind.config.js](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/tailwind.config.js>), [styles/global.scss](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/styles/global.scss>), [pages/index.tsx](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/pages/index.tsx>), [components/Card.tsx](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/components/Card.tsx>), [components/Head.tsx](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/components/Head.tsx>), [hooks/useWalletContext.tsx](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/hooks/useWalletContext.tsx>), [hooks/useSyntheticLoot.tsx](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/hooks/useSyntheticLoot.tsx>), [utils/newLists.ts](<https://github.com/lootproject/website/blob/4333f1e8faba69ec728e77af6a7f3358de4d7d70/utils/newLists.ts>).

## thirdweb marketplace-v3: dApp sàn NFT Next.js App Router, nền gradient và nút kết nối ví (7/10)

**Là khuôn chuẩn cho:** khuôn dApp sàn NFT đầu cuối: Navbar kính mờ có ConnectButton, trang mua/bán, lưới listing và đấu giá đọc từ hợp đồng, skeleton khi tải

[liên kết](https://github.com/thirdweb-example/marketplace-v3) · `thirdweb-example/marketplace-v3` · license: Apache-2.0 · ★ 135 (2026-12-18) · đọc mã tại `6e8656bb`

**Vì sao hay:**

- app/layout.tsx đặt ảnh hero-gradient.png full màn hình làm nền (opacity-75, -z-10), bọc ThirdwebProvider, Toaster react-hot-toast và Navbar; nội dung trong max-w-7xl px-8.
- components/Navbar/index.tsx: thanh fixed, bg-transparent backdrop-blur-md, logo + liên kết Buy/Sell + ConnectButton theme dark với client và chain từ cấu hình.
- components/ListingGrid/ListingGrid.tsx là server component gọi getAllValidListings/getAllValidAuctions song song bằng Promise.all, lọc theo địa chỉ bộ sưu tập rồi truyền xuống NFTGrid; có NFTGridLoading với 20 khung và Skeleton riêng.
- const/contracts.ts gom mạng, địa chỉ marketplace và bộ sưu tập vào một tệp với chú thích từng bước; lib/client.ts ném lỗi rõ khi thiếu client id.

**Học được:**

- Gom cấu hình chuỗi/hợp đồng vào một tệp có chú thích bước làm.
- Dùng server component để lấy dữ liệu on-chain, giao diện ví chỉ chạy ở client.
- Navbar kính mờ trên nền gradient cho bản sắc web3 mà không cần ảnh nặng.
- Luôn có trạng thái tải (skeleton) và trạng thái rỗng có lời.

**Cách áp dụng:** Đọc app/layout.tsx, components/Navbar/index.tsx, components/ListingGrid/ListingGrid.tsx và const/contracts.ts. Áp cho dApp sàn NFT hoặc trang cửa hàng vật phẩm số trên chuỗi EVM.

**Tránh/giới hạn:** README ghi repo đã lỗi thời và không còn bảo trì (có mẫu mới marketplace-template). Địa chỉ hợp đồng, logo, ảnh gradient trong repo là mẫu của hãng, không sao chép làm thương hiệu; thay bằng của bạn. Giao diện khá tối giản, chủ yếu đáng học ở cấu trúc dữ liệu hơn là mỹ thuật.

Điểm: nổi tiếng 1/3 · chất lượng 2/3 · áp dụng được 2/2 · quyền dùng 2/2. Đã đọc: `LICENSE.md`, `README.md`, `app/layout.tsx`, `components/Navbar/index.tsx`, `components/NFT/NFTGrid.tsx`, `components/ListingGrid/ListingGrid.tsx`, `const/contracts.ts`, `lib/client.ts`.

Nguồn ghim: [app/layout.tsx](<https://github.com/thirdweb-example/marketplace-v3/blob/6e8656bbe795e5799907c580ee70352830419fa1/app/layout.tsx>), [components/Navbar/index.tsx](<https://github.com/thirdweb-example/marketplace-v3/blob/6e8656bbe795e5799907c580ee70352830419fa1/components/Navbar/index.tsx>), [components/NFT/NFTGrid.tsx](<https://github.com/thirdweb-example/marketplace-v3/blob/6e8656bbe795e5799907c580ee70352830419fa1/components/NFT/NFTGrid.tsx>), [components/ListingGrid/ListingGrid.tsx](<https://github.com/thirdweb-example/marketplace-v3/blob/6e8656bbe795e5799907c580ee70352830419fa1/components/ListingGrid/ListingGrid.tsx>), [const/contracts.ts](<https://github.com/thirdweb-example/marketplace-v3/blob/6e8656bbe795e5799907c580ee70352830419fa1/const/contracts.ts>), [lib/client.ts](<https://github.com/thirdweb-example/marketplace-v3/blob/6e8656bbe795e5799907c580ee70352830419fa1/lib/client.ts>).

## NAFT: landing sàn NFT HTML/CSS/JS thuần, nền tối điểm vàng, thẻ sản phẩm có tim yêu thích (6/10)

**Là khuôn chuẩn cho:** khuôn landing page sàn giao dịch NFT một trang: hero, sản phẩm mới, giới thiệu, khám phá, người bán hàng đầu, footer

[liên kết](https://github.com/codewithsadee/naft-nft_marketplace) · `codewithsadee/naft-nft_marketplace` · license: Không có tệp LICENSE (README ghi 'free to use') · ★ 79 (2026-12-18) · đọc mã tại `39895294`

**Vì sao hay:**

- index.html chia thẳng thành section có tên: hero, new-product, about, explore-product, top-seller rồi footer; hero có tiêu đề lớn với chữ NFT nhấn màu, đoạn mô tả và nhóm hai nút btn-primary/btn-secondary.
- assets/css/style.css mở đầu bằng khối biến :root cho màu hsl (golden-puppy hsl(47 100% 49%), eerie-black, jet, onyx), thang cỡ chữ --fs-1..--fs-10, --transition; có các mốc @media min-width 450/650/768/1024/1200 theo hướng mobile-first.
- Trạng thái tương tác viết bằng :is(:hover, :focus) cho nút, link nav và nút yêu thích; thanh cuộn tuỳ biến đổi màu khi hover.
- assets/js/script.js chỉ 37 dòng: bật/tắt menu bằng data-navbar-toggle-btn, đổi trạng thái nút wishlist, hiện nút go-to-top khi cuộn quá 800px — dùng thuộc tính data- làm điểm bám, không phụ thuộc framework.

**Học được:**

- Dùng biến CSS cho màu/cỡ chữ/transition rồi viết toàn bộ phần còn lại từ biến.
- Gắn hành vi JS bằng thuộc tính data- để tách khỏi class tạo kiểu.
- Giữ trang tĩnh nhẹ: không build, không framework, vẫn đủ hero, lưới thẻ và nav di động.

**Cách áp dụng:** Đọc index.html, assets/css/style.css, assets/js/script.js. Áp cho landing sàn NFT, trang mint, hoặc landing token/dự án web3 nhỏ cần nhẹ và chạy trên hosting tĩnh.

**Tránh/giới hạn:** Repo không có tệp LICENSE (README ghi 'free to use' nhưng không phải giấy phép): chỉ dùng làm tham khảo bố cục, không sao chép mã, hình, văn bản hay asset; ảnh NFT trong repo của tác giả. Chưa kiểm tra trợ năng (icon dùng ion-icon). Đây là mẫu tĩnh, không có kết nối ví.

Điểm: nổi tiếng 1/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `index.html`, `assets/css/style.css`, `assets/js/script.js`.

Nguồn ghim: [README.md](<https://github.com/codewithsadee/naft-nft_marketplace/blob/39895294d1ce6c88cd3ff988f3e17718593297aa/README.md>), [index.html](<https://github.com/codewithsadee/naft-nft_marketplace/blob/39895294d1ce6c88cd3ff988f3e17718593297aa/index.html>), [assets/css/style.css](<https://github.com/codewithsadee/naft-nft_marketplace/blob/39895294d1ce6c88cd3ff988f3e17718593297aa/assets/css/style.css>), [assets/js/script.js](<https://github.com/codewithsadee/naft-nft_marketplace/blob/39895294d1ce6c88cd3ff988f3e17718593297aa/assets/js/script.js>).
