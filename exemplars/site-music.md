<!-- File sinh tự động bởi scripts/build_exemplars.py; sửa data/exemplars.json rồi chạy lại. -->

# Mẫu tham khảo: Website ngành Âm nhạc, nghệ sĩ (2 mẫu)

Mẫu website hoàn chỉnh đẹp theo từng ngành nghề, có mã nguồn mở để đọc bố cục, thành phần và cách dựng. Điểm theo [tiêu chí](README.md#tiêu-chí-và-điểm); sắp theo điểm giảm dần. Mỗi mẫu dẫn nguồn ghim commit; đây là tóm tắt bằng lời của kho, không phải bản sao nội dung gốc.

## Raw Funk Maharishi: website ban nhạc Jekyll với buổi diễn là bài viết và JSON-LD MusicEvent (6/10)

**Là khuôn chuẩn cho:** khuôn website ban nhạc chạy GitHub Pages: lịch diễn, thành viên, album, âm thanh SoundCloud, video, merch, đặt lịch; dữ liệu trong YAML

[liên kết](https://github.com/rawfunkmaharishi/rawfunkmaharishi.github.io) · `rawfunkmaharishi/rawfunkmaharishi.github.io` · license: MIT (LICENSE.md; ảnh và bản thu theo CC BY-NC-SA ghi trong _data) · ★ 71 (2026-12-18) · đọc mã tại `2e7af914`

**Vì sao hay:**

- \_config.yml đặt defaults theo path: bài trong gigs dùng layout gig, pretitle "Gig", gig\_og true, no\_title true; \_includes/gig.html định dạng ngày theo cờ with\_day/with\_year.
- \_includes/json-ld.html phát JSON-LD schema.org MusicEvent (name, startDate, location Place, performer MusicGroup) cho từng buổi diễn.
- \_includes/next-gig-flash.html dựng mảng gigs từ site.categories.gigs rồi chọn buổi kế tiếp, coi buổi diễn hết hạn sau 2 giờ kể từ giờ bắt đầu và chèn một thanh "Next gig" vào trang.
- \_data gồm band.yml (tên, nhạc cụ, ảnh, người chụp, giấy phép), venues.yml (vĩ độ/kinh độ cho bản đồ), soundcloud.yaml, merchandise.yml, links.yml; mọi ảnh/âm thanh ghi giấy phép CC kèm người chụp, có \_includes/license\_note.html.

**Học được:**

- Biến mỗi buổi diễn thành một bài viết có front matter để vừa ra danh sách, vừa ra trang riêng, vừa ra JSON-LD.
- Ghi tác giả và giấy phép của từng ảnh/bản thu trong dữ liệu và hiển thị ở chân trang.
- Cho thanh "buổi diễn kế tiếp" tự hết hạn theo giờ diễn thay vì sửa tay.

**Cách áp dụng:** Đọc \_config.yml, \_includes/json-ld.html, \_includes/next-gig-flash.html và \_data/band.yml. Dùng cho ban nhạc, nghệ sĩ độc lập, dàn nhạc hay câu lạc bộ cần trang lịch diễn dễ cập nhật không cần máy chủ.

**Tránh/giới hạn:** Repo ghi "Deprecated band website"; Bootstrap 3, Leaflet 0.7.7 và jQuery/moment cũ, một số URL http. Mã là MIT nhưng ảnh, âm thanh dùng CC BY-NC-SA nên không sao chép ảnh, bản thu, tên và logo ban nhạc; không dùng thương mại.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 1/2. Đã đọc: `README.md`, `LICENSE.md`, `_config.yml`, `_data/band.yml`, `_data/venues.yml`, `_data/soundcloud.yaml`, `_data/merchandise.yml`, `_includes/gig.html`, `_includes/json-ld.html`, `_includes/next-gig-flash.html`, `_layouts/default.html`.

Nguồn ghim: [\_config.yml](<https://github.com/rawfunkmaharishi/rawfunkmaharishi.github.io/blob/2e7af914b51c551f23deb151869376b3e95305b1/_config.yml>), [\_includes/json-ld.html](<https://github.com/rawfunkmaharishi/rawfunkmaharishi.github.io/blob/2e7af914b51c551f23deb151869376b3e95305b1/_includes/json-ld.html>), [\_includes/next-gig-flash.html](<https://github.com/rawfunkmaharishi/rawfunkmaharishi.github.io/blob/2e7af914b51c551f23deb151869376b3e95305b1/_includes/next-gig-flash.html>), [\_data/band.yml](<https://github.com/rawfunkmaharishi/rawfunkmaharishi.github.io/blob/2e7af914b51c551f23deb151869376b3e95305b1/_data/band.yml>), [LICENSE.md](<https://github.com/rawfunkmaharishi/rawfunkmaharishi.github.io/blob/2e7af914b51c551f23deb151869376b3e95305b1/LICENSE.md>).

## Oroko Radio: website đài phát thanh độc lập Next.js + Payload CMS với player trực tiếp (5/10)

**Là khuôn chuẩn cho:** khuôn website đài radio/nhạc: lịch show, hồ sơ nghệ sĩ, thể loại, tin, trình phát trực tiếp và nghe lại

[liên kết](https://github.com/Oroko-Radio/orokodotlive) · `Oroko-Radio/orokodotlive` · license: Không có LICENSE (mặc định bảo lưu mọi quyền) · ★ 18 (2026-12-18) · đọc mã tại `3077d159`

**Vì sao hay:**

- collections/Shows.ts và Artists.ts khai báo collection Payload: read công khai, create/update/delete chỉ khi có user, preview qua /api/preview kèm previewSecret, livePreview, drafts autosave 375ms; trường show gồm title, slug, date, isFeatured, lead, mixcloudLink, coverImage, content richText, genres và artists (relationship).
- app/(web)/radio/page.tsx lọc theo category/genre/page từ searchParams, decode tên từ URL, revalidate 300 giây, phân trang bằng SHOWS\_PAGE\_SIZE và LoadMoreButton.
- components/LivePlayer.tsx hiển thị trạng thái schedule/offAir/defaultPlaylist; hooks/useRadioCult.ts dùng SWR gọi API lịch phát trực tiếp rồi lấy tên nghệ sĩ; usePlayerState.ts đồng bộ audio element với react-ridge-state và gỡ player Mixcloud khi phát live.
- components/Slider.tsx có SliderContext, react-swipeable và các hook useSliding/useSizeElement cho băng chuyền show; dữ liệu có cả lib/contentful cũ và lib/payload mới (đang chuyển CMS).

**Học được:**

- Mô hình hóa show, nghệ sĩ, thể loại, thành phố thành collection quan hệ để lọc và liên kết được.
- Cho biên tập viên có preview/live preview và bản nháp tự lưu.
- Tách trạng thái phát nhạc ra store dùng chung để player không bị ngắt khi chuyển trang.

**Cách áp dụng:** Đọc collections/Shows.ts, app/(web)/radio/page.tsx, components/LivePlayer.tsx và hooks/useRadioCult.ts. Dùng cho đài radio, nhãn thu, lễ hội nhạc hoặc hãng podcast cần CMS và player trực tiếp.

**Tránh/giới hạn:** Repo không có LICENSE nên mặc định mọi quyền được giữ: chỉ tham khảo bố cục và cách tổ chức, không sao chép mã, nội dung hay asset. Khóa API RadioCult đặt ở biến NEXT\_PUBLIC\_ nên lộ ra phía trình duyệt, tự dùng khóa riêng/proxy phía server; README sơ sài, lẫn mã Contentful lẫn Payload. Logo Oroko, nghệ sĩ và bản thu thuộc đài.

Điểm: nổi tiếng 0/3 · chất lượng 3/3 · áp dụng được 2/2 · quyền dùng 0/2. Đã đọc: `README.md`, `collections/Shows.ts`, `collections/Artists.ts`, `components/LivePlayer.tsx`, `components/Slider.tsx`, `hooks/useRadioCult.ts`, `hooks/usePlayerState.ts`, `app/(web)/radio/page.tsx`.

Nguồn ghim: [collections/Shows.ts](<https://github.com/Oroko-Radio/orokodotlive/blob/3077d1593d3e39052e559c79010e37bde760044b/collections/Shows.ts>), [app/(web)/radio/page.tsx](<https://github.com/Oroko-Radio/orokodotlive/blob/3077d1593d3e39052e559c79010e37bde760044b/app/(web)/radio/page.tsx>), [components/LivePlayer.tsx](<https://github.com/Oroko-Radio/orokodotlive/blob/3077d1593d3e39052e559c79010e37bde760044b/components/LivePlayer.tsx>), [hooks/useRadioCult.ts](<https://github.com/Oroko-Radio/orokodotlive/blob/3077d1593d3e39052e559c79010e37bde760044b/hooks/useRadioCult.ts>).
