# 01 · Giao diện web và app

**Đích:** người dùng thật làm xong việc chính trên điện thoại lẫn máy tính, giao diện có bản sắc riêng, và mọi lỗi hiển thị đều bị máy bắt trước khi phát hành.

Gồm các hạng mục: `design-skill`, `design-tool`, `ui-library`, `layout-template`, `ai-ui-generator`, `agentic-ui`, `frontend`, `mobile`, `localization`.

> Làm một việc cụ thể (form, bảng lớn, tốc độ, đa ngôn ngữ…): xem [frontend theo 18 loại việc](01-frontend-chi-tiet.md); [thiết kế giao diện theo 15 loại việc](01-thiet-ke-chi-tiet.md) (phong cách, màu, chữ, dashboard, Figma); [app di động theo 11 loại việc](01-mobile-chi-tiet.md) (chọn cách làm, thông báo, lên App Store và Google Play); [mẫu trang, AI sinh giao diện, đa ngôn ngữ theo 13 loại việc](01-mau-ngon-ngu-chi-tiet.md) (chọn mẫu, dựng từ ảnh, tách chuỗi, dấu tiếng Việt).

## Thế nào là đạt

| Kiểm | Ngưỡng | Cách đo | Căn cứ |
|---|---|---|---|
| Tương phản chữ | ≥ 4,5:1; chữ lớn ≥ 3:1; viền và biểu tượng có nghĩa ≥ 3:1 | [dequelabs/axe-core](../06-ui-ux-design/README.md#ch-axe-core) và đo lại bằng mắt trên ảnh nền | [WCAG 2.2](https://www.w3.org/TR/WCAG22/) 1.4.3, 1.4.11 |
| Không vỡ khi hẹp | Không cuộn ngang ở bề rộng 320 CSS px | Playwright chụp 320, 375, 768, 1440 | WCAG 2.2, 1.4.10 |
| Vùng chạm | ≥ 24 × 24 CSS px (có ngoại lệ) | Đo hộp phần tử trong trình duyệt | WCAG 2.2, 2.5.8 |
| Bàn phím | Đi hết luồng chính, tiêu điểm luôn thấy, không bị thanh dính che | Người thử bằng Tab, Enter, Esc | WCAG 2.2, 2.4.11 |
| Tốc độ thật | LCP ≤ 2,5 giây, INP ≤ 200 ms, CLS ≤ 0,1 ở phân vị 75, tách mobile và desktop | [GoogleChrome/web-vitals](../30-software-testing-quality/README.md#ch-web-vitals) trên người dùng thật | [web.dev](https://web.dev/articles/vitals) |
| Hiểu và làm được | 5 người mỗi nhóm người dùng, sửa rồi thử lại | Giao việc, im lặng quan sát | [NN/g](https://www.nngroup.com/articles/how-many-test-users/); chỉ đúng cho nghiên cứu định tính, đo số liệu cần ít nhất 20 |
| Đủ trạng thái | Rỗng, đang tải, lỗi, một mục, rất nhiều mục, chữ dài | Mỗi trạng thái một story | Đề xuất |

Công cụ tự động chỉ bắt được một phần lỗi tiếp cận. Tiêu chí nào chưa kiểm thì ghi "chưa kiểm", không ghi "đạt".

## Làm theo thứ tự

1. **Viết đề bài nửa trang.** Ai dùng, đang ở đâu, việc chính là gì, hành động nào là thành công, điều gì cấm. *Ra:* một câu cho mỗi màn: "màn này giúp [ai] [làm gì]".
2. **Chọn hướng bằng mẫu thật.** Lấy 3–5 ảnh tham chiếu, ghi rõ lấy gì từ mỗi ảnh (nhịp, chữ, màu), không chép nguyên. Dựng 2–3 hướng khác hẳn nhau cho cùng một màn rồi chọn một.
3. **Chốt hợp đồng thiết kế** trong `DESIGN.md`: thang chữ, thang khoảng cách, màu theo vai trò (nền, chữ, nhấn, lỗi), bo góc, bóng. Mã chỉ dùng token, không dùng số rời.
4. **Vẽ luồng trước màn.** Mỗi trạng thái lỗi phải có lối ra. Bỏ mọi bước không phục vụ việc chính.
5. **Làm một màn khó nhất cho đạt** với nội dung thật bằng tiếng Việt có dấu, đủ trạng thái, ở bề rộng nhỏ nhất trước. Chưa đạt thì chưa làm màn thứ hai.
6. **Tách component** từ màn đã đạt, mỗi component có story cho từng trạng thái.
7. **Dựng cổng máy:** lint token, axe, so ảnh với bản đã duyệt, chạy trong CI. Mỗi cổng phải có một ca cố tình sai chứng minh nó chặn được.
8. **Thử với người thật**, sửa, thử lại. Sau phát hành theo dõi tỷ lệ hoàn thành việc chính.

### Riêng cho app di động

Thử trên máy thật tầm trung, không chỉ trình giả lập. Kiểm bàn phím che ô nhập, vùng tai thỏ, nút Back, mất mạng giữa chừng, app bị hệ điều hành đóng rồi mở lại. E2E: [wix/Detox](../30-software-testing-quality/README.md#n2-detox) cho React Native, [leancodepl/patrol](../30-software-testing-quality/README.md#n2-patrol) cho Flutter. Đo hiệu năng Android: [bamlab/flashlight](../30-software-testing-quality/README.md#n2-flashlight).

### Riêng cho đa ngôn ngữ

Không nối chuỗi. Dùng [lingui/js-lingui](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02) hoặc [i18next/i18next](../06-ui-ux-design/README.md#i18n-lifecycle-2026-11-02). Chạy thử với ngôn ngữ giả để lộ chỗ tràn: câu dài thêm 30–40% (đề xuất), nhãn và nút dưới 10 ký tự thử gấp ba, vì từ tiếng Anh sang tiếng châu Âu [chuỗi ngắn có thể dài gấp 2–3 lần](https://www.w3.org/International/articles/article-text-size). Chuẩn hóa chữ Việt về NFC, chọn font có đủ dấu, nới dòng cao để dấu chồng không bị cắt.

## Công cụ tối thiểu

| Cần | Chọn | Ghi chú |
|---|---|---|
| Skill định hướng thẩm mỹ | **Một** trong [anthropics/claude-plugins-official](../03-agentic-patterns-loops/README.md#ch-ralph-wiggum-loop-plugin) (frontend-design), [nextlevelbuilder/ui-ux-pro-max-skill](../06-ui-ux-design/README.md#ch-ui-ux-pro-max), [Leonxlnx/taste-skill](../06-ui-ux-design/README.md#ch-taste-skill) | Dùng nhiều skill gu cùng lúc dễ mâu thuẫn |
| Bắt "mùi AI" bằng máy | [pbakaus/impeccable](../19-agentic-video-media/README.md#3h-kiểm-ảnh-ai-video-stack-remotion-skills-blender-và-blender-mcp-faster-whisper-chatterbox-gsap-ảnh-người-dùng-gửi-đọc-mã-8112026) | Phát hiện tất định, chạy được ở hook và CI |
| Nền component | [shadcn-ui/ui](../06-ui-ux-design/README.md#ch-shadcn-ui) | Mã nằm trong repo của bạn; phải đổi token, để mặc định sẽ giống mọi nơi |
| Hợp đồng component | [storybookjs/storybook](../06-ui-ux-design/README.md#storybook-addon-vitest-factory) | Story là ca kiểm |
| Kiểm trên trình duyệt | [microsoft/playwright](../11-browser-computer-use-sandbox/README.md#playwright) + [mapbox/pixelmatch](../06-ui-ux-design/README.md#ch-pixelmatch) | So ảnh phải chạy trong cùng một môi trường để tránh lệch font |

## Sai hay gặp

- Nói "làm đẹp, hiện đại" mà không có mẫu. Kết quả là nền tím chuyển sắc và ba thẻ giống nhau.
- Duyệt bằng nội dung giả ngắn gọn, đến khi có dữ liệu thật thì vỡ.
- Thêm chuyển động để che bố cục yếu.
- Để model tự chấm điểm đẹp rồi dùng điểm đó làm cổng. Nhận xét của model chỉ để gợi ý; xem [PLAYBOOK §5.1](../PLAYBOOK.md#51-mười-nguyên-tắc-rút-ra-từ-bằng-chứng).
- Ghi "đạt WCAG 2.2" khi công cụ mới bật bộ luật 2.1.

## Câu giao việc

> Làm màn [tên] cho [ai], việc chính là [gì]. Theo `DESIGN.md` và ảnh tham chiếu: lấy [nhịp chữ] của ảnh 1, [màu] của ảnh 2. Trước khi code, đưa 2 hướng bố cục khác nhau kèm lý do. Sau khi tôi chọn: làm đủ trạng thái rỗng, tải, lỗi, chữ dài. Xong khi không cuộn ngang ở 320 px, axe không còn lỗi, đi hết luồng bằng bàn phím. Tự chụp 320, 375, 1440 và chỉ ra 3 điểm còn yếu nhất.

## Nguồn và giới hạn

WCAG 2.2, web.dev, NN/g và W3C đọc ngày 27/12/2026; phần thân tiêu chí WCAG đọc qua bản trích, nên đối chiếu nguyên văn trước khi dùng cho nghiệm thu pháp lý. Chi tiết từng công cụ: [mục 06](../06-ui-ux-design/README.md), [PLAYBOOK §3 và §5](../PLAYBOOK.md#3-thiết-kế-giao-diện-motion--media).
