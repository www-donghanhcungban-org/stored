# Nghe: chép lời, tách người nói, chép trực tiếp

## Chọn máy chép

| Việc | Mặc định | Đổi khi |
|---|---|---|
| Tệp tiếng Việt, tự chạy | faster-whisper với `large-v3`, so với PhoWhisper trên mẫu của bạn | Máy yếu: `turbo` (khoảng 6 GB VRAM, bản `large` khoảng 10 GB) |
| Cần mốc từng từ, nhiều người nói | WhisperX: chép, căn từ, rồi tách người. Model căn tiếng Việt nó tự tải (`wav2vec2-base-vi-vlsp2020`) **cấm thương mại** (CC BY-NC 4.0); khâu tách người cần token Hugging Face và bấm chấp nhận điều khoản | Dùng để kinh doanh: lấy mốc từ của faster-whisper (`word_timestamps=True`), hoặc truyền `--align_model` có giấy phép hợp. Mỗi người có micro riêng: chép từng kênh, bỏ khâu tách |
| Gọi dịch vụ | Scribe `scribe_v3` của ElevenLabs | Tệp không được rời máy |
| Chữ hiện lúc đang nói | sherpa-onnx, vosk, hoặc `scribe_v3_live` | Không dùng Whisper: nó cần cả đoạn 30 giây mới chép tốt |

Bản `.en`, bản `distil` và nhiều mặc định của công cụ gói sẵn chỉ nghe tiếng Anh. Đưa tiếng Việt vào vẫn ra chữ, thường là một câu tiếng Anh trôi chảy nhưng sai nghĩa. Luôn ghi rõ tên model và `language="vi"`. `task="translate"` chỉ dịch sang tiếng Anh.

## Trước khi chép

- Tách riêng từng kênh **trước** khi hạ về một kênh 16 kHz. Tổng đài thường để khách một kênh, nhân viên một kênh: trộn lại là mất nhãn người nói miễn phí.
- Lọc đoạn không có tiếng người bằng VAD. Whisper viết ra câu không ai nói ở đoạn im lặng và nhạc chờ, hoặc lặp một câu nhiều lần.
- Tệp trên 30 phút: cắt ở chỗ lặng, chép từng đoạn, cộng lại mốc giờ của đoạn vào mọi từ. Cắt giữa câu làm sai hai đầu.
- Tên riêng, thuật ngữ: Whisper nhận qua `initial_prompt`; Scribe nhận qua `keyterms`. Chỉ đưa từ thật sự có thể xuất hiện: danh sách dài làm model nghe ra những từ đó cả khi không ai nói.
- Lọc ồn chỉ khi đã đo thấy WER giảm trên chính bản ghi đó. Nhiều bộ lọc làm tai người dễ nghe hơn nhưng máy nghe kém đi.

## Dấu hiệu bản chép hỏng

- Hơn 20% từ là ký hiệu nhạc hoặc ký tự lỗi: coi là chép hỏng, không dọn tay (HyperFrames).
- Từ bắt đầu trong khoảng lặng đo được bằng `ffmpeg -i vao.wav -af silencedetect=noise=-35dB:d=0.6 -f null -`: nghi bịa.
- Từ dài dưới 0,05 giây: mốc giờ không tin được.
- Một câu lặp từ ba lần: chép lại riêng đoạn đó, tắt ngữ cảnh trước bằng `condition_on_previous_text=False`.
- "Cảm ơn các bạn đã theo dõi", "Hãy đăng ký kênh": câu bịa điển hình trên đoạn không có tiếng người.

## Chấm

Chấm trên ghi âm thật của bạn, chia theo vùng giọng và mức ồn. Mở đầu 50–100 đoạn 5–20 giây (đề xuất), có vài đoạn chỉ có tiếng ồn để bắt chữ bịa.

`python3 scripts/doi_chieu_loi.py mau.csv --ten ten-rieng.txt` nhận cột `id, nhom, chuan, may`; đưa hai bên về cùng cách viết số, dấu thanh, dấu câu rồi mới so. Không làm bước này thì "1.500.000đ" và "một triệu năm trăm nghìn đồng" bị tính là sai năm sáu từ, "hoà" và "hòa" cũng bị tính sai.

Lỗi từ 6% vẫn có thể hỏng cả bản ghi nếu số tiền sai. Đọc ba cột riêng: lỗi từ, cụm số đúng, tên đúng. Script tính cụm số là sai cả khi máy chỉ **thêm** từ số sát mép: 15 nghìn thành 115 nghìn, 500 thành 500 nghìn.

## Tách người nói

- Whisper không tách người. Nhãn `SPEAKER_01` là một giọng, không phải một danh tính: người gán tên bằng tay sau khi nghe thử.
- Biết số người thì khai (`num_speakers`); không biết mới chỉnh ngưỡng. Scribe chỉ nhận `diarization_threshold` khi không khai số người.
- WhisperX căn từ theo bảng chữ của model căn: cụm viết bằng chữ số có thể **không có mốc giờ**. Mã phía sau phải chịu được từ thiếu `start`, lấy mốc của từ liền trước.
- Hai người nói chồng nhau: mọi máy đều kém. Đánh dấu đoạn đó cho người nghe.
- Muốn cắt video theo lời thì đừng bật `no_verbatim`: tiếng ậm ừ biến mất khỏi chữ nhưng vẫn còn trong tiếng.

## Biên bản họp

Đã có ghi chú, chỉ cần chia việc và theo dõi thì dùng `kho-du-an-ho-tro`. Làm từ bản ghi: mỗi quyết định và việc cần làm kèm mốc giờ bấm nghe lại được. Bốn chỗ AI hay sai:

- "Sẽ xem xét", "chắc là được" thành "đã đồng ý". Ghi nguyên mức cam kết.
- Tự điền người phụ trách và hạn. Không ai nói thì ghi "chưa giao", "chưa có hạn".
- Bỏ mất ý phản đối và câu hỏi chưa ai trả lời.
- Số nói rồi đính chính ("mười lăm, à không, mười sáu"): lấy lần cuối, ghi cả mốc của lần đính chính.

## Chép trực tiếp

- Hai loại chữ: **tạm** (được phép đổi) và **đã chốt** (không đổi nữa). Chỉ lưu và chỉ hành động trên chữ đã chốt. Hiển thị là phần đã chốt nối với phần tạm; ghi đè cả dòng là mất chữ ở mỗi lần chốt.
- Scribe trực tiếp mặc định chốt **thủ công**. Dùng micro mà không bật chốt theo VAD thì chờ mãi không có chữ chốt nào. Chốt thủ công thì gọi mỗi 20–30 giây; không gọi thì 90 giây máy tự chốt.
- Bật micro và mở kết nối cùng lúc, giữ tiếng vào bộ đệm rồi đẩy khi kết nối xong; nếu không thì mất vài từ đầu.
- `MediaRecorder` cho tệp có vỏ (webm, mp4), không phải PCM thô. Gửi vào luồng đòi PCM thì ra rác hoặc im lặng; lấy mẫu bằng `AudioWorklet`.
- Trình duyệt không giữ khóa API: máy chủ cấp token dùng một lần, hoặc làm trạm chuyển tiếp.
