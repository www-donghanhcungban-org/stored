# Nguồn

Đọc ngày 27/12/2026, viết lại bằng lời của kho; không chép nguyên văn. Các bước chưa được chạy lại trên dự án thật.

| Repo, commit | Tệp đã đọc | Giấy phép | Lấy gì |
|---|---|---|---|
| [earthtojake/text-to-cad](https://github.com/earthtojake/text-to-cad) `505e299` | cad (manufacturing-printing, cnc, sheet-metal; một phần build123d-modeling, inspection, exports, 2d-profiles), engineering-drawing, print3d, fea, một phần robot-simulation | MIT | Kiểm trước khi dựng, lỗi im lặng của build123d, mốc chế tạo, đọc kết quả tính bền, nguồn của khối lượng |
| [tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft) `24fb621` | một phần solidcraft-modeling, solidcraft-checking, kernel-rules | MIT hoặc Apache-2.0 (tên thương hiệu có giấy phép riêng) | Thử hai đầu dải tham số, dao cắt nhô mặt, sai lệch khi đo |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) `e4e38c1` | geopandas, simpy; một phần geomaster, uncertainty-and-units, fluidsim, cantera, lab-hardware-cad | MIT | Khai báo và chuyển hệ, phép nối không gian, một lần chạy là một mẫu |
| [opengeos/geoai-skills](https://github.com/opengeos/geoai-skills) `1f0727c` | inspect-geo, process-raster, download-data, search-stac, overture-data | MIT | Kiểm tệp trước khi xử lý |
| [mapbox/mapbox-agent-skills](https://github.com/mapbox/mapbox-agent-skills) `e0cc1e1` | mapbox-token-security, mapbox-geospatial-operations, mapbox-web-performance-patterns | MIT | Khóa bản đồ, chọn đường chim bay hay đường đi, ngưỡng số điểm |
| [timescale/pg-aiguide](https://github.com/timescale/pg-aiguide) `973ba41` | design-postgis-tables | Apache-2.0 | Chọn `geometry` hay `geography` |
| [Trang nền](https://github.com/www-donghanhcungban-org/stored/blob/main/recipes/14-cad-ban-do-chi-tiet.md) và [hồ sơ mục 27](https://github.com/www-donghanhcungban-org/stored/blob/main/27-3d-cad-bim-engineering/README.md) | các phần liên quan | kho này | VN-2000, IFC, IDS, BCF, ảnh bay, nghiên cứu lưới |

Văn bản, tài liệu mở thêm cùng ngày:

- [Thông tư 26/2024/TT-BTNMT](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/01/26-btnmt.pdf): Điều 3 (múi 3 độ, k₀ = 0,9999), Điều 5 (gốc X, Y), Phụ lục số 01.
- Thông tư 23/2025/TT-BNNMT, Điều 8: khoản 4 (giữ trục của bản đồ lập trước sáp nhập), khoản 5 (Phụ lục số 01 mới). Đọc bản PDF do trang thuvienphapluat.vn lưu; cổng của Bộ không tải được.
- [Tài liệu điểm khống chế của OpenDroneMap](https://docs.opendronemap.org/gcp/) và `opendm/gcp.py`.

## Mâu thuẫn và cách chọn

| Điểm | Khác nhau | Kho chọn |
|---|---|---|
| Khe hở lắp in 3D | 0,76 mm và khoảng 0,3 mm | Hai trường hợp khác nhau: khớp in liền và lắp sau khi in |
| Hình trong PostGIS | lưu 4326 cho tiện; hoặc lưu hệ chiếu | Một tỉnh, cần đo: lưu hệ chiếu gốc, chuyển khi hiển thị |
| Phép chiếu bản vẽ | góc thứ ba mặc định | Hỏi xưởng, ghi ký hiệu |
| GeoParquet | 1.1 mặc định; 2.0 đã có đặc tả | 1.1 tới khi mọi bên đọc được 2.0 |
| Kiểm bằng ảnh | công cụ web thiên về nhìn; text-to-cad đòi đo | Đo để kết luận, nhìn để tìm nghi vấn |

## Chưa chắc

- Không skill nào đã đọc nói về VN-2000 hoặc IFC. Phần đó dựa trên trang nền và hồ sơ của kho.
- Cách dùng góc thứ nhất trong nước là kinh nghiệm chung, chưa trích văn bản.
- Chưa loại trừ có văn bản sau Thông tư 23/2025 sửa tiếp bảng kinh tuyến trục.
- Phép chiếu trong script đã so với `pyproj` ở 4 điểm, lệch dưới 0,001 mm; chưa so với mốc thật.
- Mốc chế tạo là của vài hãng dịch vụ, xưởng của bạn có thể khác.
