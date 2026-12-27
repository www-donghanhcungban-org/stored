# 13 · Huấn luyện và phục vụ mô hình theo từng loại việc

Ba hạng mục `inference`, `model-training`, `data-curation` tách thành 12 loại việc. Mỗi loại đi trọn quy trình: chuẩn bị → bắt đầu từ → làm → đạt khi → bàn giao → theo dõi, kèm lỗi hay gặp. Bức tranh chung và câu giao việc nằm ở [trang nhóm 13](13-huan-luyen-phuc-vu-model.md). Viết ngày 27/12/2026.

Số có liên kết là lấy từ nguồn đó. Số không có liên kết là đề xuất. Kho chưa huấn luyện hay phục vụ model nào; tham số của các công cụ này đổi nhanh, nên mở tài liệu đúng phiên bản trước khi chạy.

## Bạn đang cần làm gì

| Phần | Loại việc |
|---|---|
| Chạy | [1 Chạy trên máy cá nhân](#1-chạy-model-trên-máy-cá-nhân) · [2 Chọn mức nén](#2-chọn-mức-lượng-tử-hóa) · [3 Phục vụ nhiều người](#3-phục-vụ-nhiều-người) · [4 Đo tải và giá](#4-đo-tải-và-tính-giá) · [5 Khóa an toàn](#5-khóa-an-toàn-máy-phục-vụ) · [6 Chạy trên điện thoại, trình duyệt](#6-chạy-trên-điện-thoại-và-trình-duyệt) |
| Dữ liệu | [7 Làm dữ liệu huấn luyện](#7-làm-dữ-liệu-huấn-luyện) · [8 Dữ liệu tổng hợp](#8-dữ-liệu-tổng-hợp) |
| Huấn luyện | [9 Tinh chỉnh LoRA](#9-tinh-chỉnh-lora) · [10 Huấn luyện theo sở thích](#10-huấn-luyện-theo-sở-thích-và-phần-thưởng) · [11 Model nhỏ chuyên việc](#11-model-nhỏ-chuyên-một-việc) · [12 Quản phiên bản](#12-quản-phiên-bản-và-phát-hành) |

**Thứ tự khi muốn "model riêng":** [bộ ca đánh giá](06-danh-gia-chi-tiet.md#2-dựng-bộ-ca-kiểm) → prompt tốt → RAG → 11 nếu chỉ là phân loại → 7 → 9. Phần lớn dự án dừng được trước mục 9.

## Chạy

### 1. Chạy model trên máy cá nhân

1. **Chuẩn bị:** RAM và VRAM thật, việc cần làm, giấy phép model.
2. **Bắt đầu từ:** [ollama/ollama](../10-local-llm-rag-memory/README.md#ch-ollama) hoặc [janhq/jan](../08-awesome-lists-learning/README.md#6c513-mô-hình-ai--huấn-luyện); muốn kiểm soát: [ggml-org/llama.cpp](../10-local-llm-rag-memory/README.md#ch-llama-cpp); máy Apple: [ml-explore/mlx-lm](../10-local-llm-rag-memory/README.md#nt-mlx-lm). Ước lượng vừa máy hay không: [AlexsJones/llmfit](../08-awesome-lists-learning/README.md#6c513-mô-hình-ai--huấn-luyện).
3. **Làm:** chọn model vừa bộ nhớ, còn chỗ cho ngữ cảnh → thử 20 câu của mình → tăng cỡ khi chưa đạt → đặt độ dài ngữ cảnh đúng nhu cầu, vì nó ăn bộ nhớ.
4. **Đạt khi:** 20 câu đạt mức cần, tốc độ chịu được, máy không tràn ra đĩa.
5. **Bàn giao:** tên model đầy đủ kèm mức nén, tham số, máy.
6. **Theo dõi:** cập nhật bảo mật của phần mềm chạy.

**Hay hỏng:** ngữ cảnh mặc định ngắn nên đuôi tài liệu bị cắt mà không báo; so model lớn trên mạng với bản nén nhỏ ở máy; mở cổng ra cả mạng.

### 2. Chọn mức lượng tử hóa

1. **Chuẩn bị:** bộ ca của mình, kết quả bản gốc làm mốc.
2. **Bắt đầu từ:** mức 4 bit cỡ Q4_K_M. Theo bảng của llama.cpp, model 8B giảm từ [32,1 GB (cỡ 32 bit) xuống 4,9 GB, 70B từ 280,9 xuống 43,1 GB](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md); so với bản 16 bit thường tải về thì khoảng 16 và 140 GB.
3. **Làm:** thử 4, 5, 8 bit trên **cùng bộ ca** → xem riêng: tiếng Việt, số, mã, ngữ cảnh dài, gọi công cụ → đo tốc độ trên máy thật. Cho vLLM thì nén bằng [vllm-project/llm-compressor](../10-local-llm-rag-memory/README.md#n2-llm-compressor).
4. **Đạt khi:** giảm chất lượng nằm trong mức đã đặt ở **mọi** nhóm ca.
5. **Bàn giao:** cách nén, dữ liệu hiệu chỉnh, bảng so.
6. **Theo dõi:** đổi model là đo lại.

**Hay hỏng:** "4 bit không khác gì" lấy từ điểm tiếng Anh; nén lại bản đã nén; quên bộ nhớ cho ngữ cảnh.

### 3. Phục vụ nhiều người

1. **Chuẩn bị:** số người cùng lúc, độ dài vào và ra **thật**, mục tiêu thời gian ra chữ đầu.
2. **Bắt đầu từ:** hỏi API ngoài có rẻ hơn không. Tự chạy: [vllm-project/vllm](../10-local-llm-rag-memory/README.md#ch-vllm) hoặc [sgl-project/sglang](../10-local-llm-rag-memory/README.md#ch-sglang) với cấu hình mặc định.
3. **Làm:** đo mốc → chỉnh **một** thứ. Với vLLM, [giảm số token mỗi lượt (ví dụ 2.048) giúp chữ chảy đều hơn, tăng lên giúp ra chữ đầu nhanh hơn](https://docs.vllm.ai/en/latest/configuration/optimization.html); hay bị dừng giữa chừng để tính lại thì giảm số yêu cầu song song hoặc cho thêm bộ nhớ → phần đầu prompt giống nhau để dùng lại → hàng đợi có trần, quá thì từ chối sớm.
4. **Đạt khi:** p95 đạt ở tải thật cộng dự phòng; quá tải thì chậm có trật tự, không sập.
5. **Bàn giao:** cấu hình ghim phiên bản, sức chứa, cách thêm máy.
6. **Theo dõi:** hàng đợi, thời gian ra chữ đầu, số lần tính lại, bộ nhớ.

**Hay hỏng:** chép cấu hình trên mạng cho phiên bản khác; đo bằng câu 20 token; nâng máy phục vụ mà không chạy lại bộ ca.

### 4. Đo tải và tính giá

1. **Chuẩn bị:** mẫu yêu cầu thật đã che dữ liệu, phân bố độ dài.
2. **Bắt đầu từ:** [vllm-project/guidellm](../10-local-llm-rag-memory/README.md#nt-guidellm) hoặc [ai-dynamo/aiperf](../10-local-llm-rag-memory/README.md#aiperf).
3. **Làm:** làm nóng → tăng dần tải → vẽ độ trễ theo tải và tìm chỗ gãy → tách thời gian ra chữ đầu và nhịp ra chữ → tính tiền **mỗi việc xong**, gồm máy rảnh.
4. **Đạt khi:** nói được: ở mức X yêu cầu/giây, p95 là Y, giá Z; hòa vốn so với API ngoài ở lượng nào.
5. **Bàn giao:** kịch bản, cấu hình, biểu đồ.
6. **Theo dõi:** lượng thật so với giả định.

**Hay hỏng:** mọi yêu cầu giống nhau nên cache làm đẹp số; so hai bên khác độ dài đầu ra; tính như máy bận 100%.

### 5. Khóa an toàn máy phục vụ

1. **Chuẩn bị:** ai được gọi, từ mạng nào.
2. **Bắt đầu từ:** chỉ nghe trong mạng nội bộ, đặt sau cổng có đăng nhập.
3. **Làm:** với vLLM, [khóa API chỉ che một số đường dẫn, không được dựa vào nó một mình](https://docs.vllm.ai/en/latest/usage/security.html): hơn chục đường như `/metrics`, `/tokenize`, `/invocations` vẫn mở → ở cổng chỉ cho qua danh sách đường cần dùng, mặc định chặn hết → liên lạc giữa các máy mặc định không an toàn nên cần mạng tách biệt → không bật chế độ phát triển → tải trọng số dạng [safetensors/safetensors](../10-local-llm-rag-memory/README.md#nt-safetensors), tắt mã từ xa → vá nhanh.
4. **Đạt khi:** quét từ ngoài chỉ thấy cổng có đăng nhập; gọi thẳng từng đường quản trị bị từ chối.
5. **Bàn giao:** sơ đồ mạng, danh sách đường dẫn mở.
6. **Theo dõi:** gọi lạ, chi phí tăng vọt, bản vá.

**Hay hỏng:** Ollama mở `0.0.0.0` cho tiện; bảng điều khiển Ray ra Internet; nhật ký lưu nguyên câu hỏi khách.

### 6. Chạy trên điện thoại và trình duyệt

1. **Chuẩn bị:** vì sao phải tại máy: riêng tư, mất mạng, giá; máy yếu nhất.
2. **Bắt đầu từ:** trình duyệt: [mlc-ai/web-llm](../10-local-llm-rag-memory/README.md#webllm); điện thoại: [pytorch/executorch](../10-local-llm-rag-memory/README.md#executorch), [alibaba/MNN](../08-awesome-lists-learning/README.md#6c528-ứng-dụng-đa-nền-tảng--game) hoặc [cactus-compute/cactus](../08-awesome-lists-learning/README.md#6c513-mô-hình-ai--huấn-luyện).
3. **Làm:** việc hẹp, model nhỏ nhất đạt → tải model có tiếp tục và báo dung lượng → đo nóng máy, pin sau 10 phút → có đường lùi khi máy không đủ.
4. **Đạt khi:** chạy trên máy yếu nhất không bị hệ điều hành đóng; bộ ca đạt ở đúng bản nén đó.
5. **Bàn giao:** danh sách máy hỗ trợ, dung lượng.
6. **Theo dõi:** tỷ lệ máy rơi về đường lùi.

**Hay hỏng:** bắt tải 2 GB lúc mở app; thử trên máy mới nhất; kết quả khác nhau giữa các chip.

## Dữ liệu

### 7. Làm dữ liệu huấn luyện

1. **Chuẩn bị:** quyền dùng dữ liệu; quy ước nhãn; tập kiểm **tách ra trước tiên**.
2. **Bắt đầu từ:** [50 ví dụ viết kỹ](https://developers.openai.com/api/docs/guides/supervised-fine-tuning), đúng như lúc dùng thật.
3. **Làm:** gắn nhãn bằng [HumanSignal/label-studio](../24-ai-data-engineering/README.md#label-studio) hoặc [argilla-io/argilla](../24-ai-data-engineering/README.md#argilla) → hai người gắn chung một phần, đo độ khớp → tìm nhãn sai bằng [cleanlab/cleanlab](../24-ai-data-engineering/README.md#cleanlab) → bỏ trùng, bỏ gần trùng với tập kiểm → che dữ liệu cá nhân → **đọc tay 100 dòng**. Văn bản lớn: [huggingface/datatrove](../24-ai-data-engineering/README.md#datatrove).
4. **Đạt khi:** đọc 100 dòng ngẫu nhiên, số lỗi dưới mức đặt trước; không dòng kiểm nào nằm trong tập học.
5. **Bàn giao:** phiếu dữ liệu: nguồn, quyền, cách lọc, giới hạn; phiên bản bằng [treeverse/dvc](../24-ai-data-engineering/README.md#dvc-factory-artifact).
6. **Theo dõi:** ca sai mới quay lại thành dữ liệu.

**Hay hỏng:** thêm 10.000 dòng khi 50 dòng đầu chưa đúng; ví dụ dạy model bịa khi thiếu dữ kiện; chia ngẫu nhiên khi các dòng cùng một khách.

### 8. Dữ liệu tổng hợp

1. **Chuẩn bị:** điều khoản của model sinh dữ liệu có cho huấn luyện không; lỗ hổng cụ thể cần lấp.
2. **Bắt đầu từ:** [argilla-io/distilabel](../24-ai-data-engineering/README.md#distilabel) hoặc [bespokelabsai/curator](../24-ai-data-engineering/README.md#nt-bespoke-curator) với hạt giống là dữ liệu **thật**.
3. **Làm:** đa dạng chủ đề, độ dài, giọng → kiểm bằng mã khi có đáp án → lọc trùng → người đọc mẫu → trộn với dữ liệu thật, thử vài tỷ lệ.
4. **Đạt khi:** thêm vào thì hơn trên tập kiểm **thật**, không phải tập kiểm tổng hợp.
5. **Bàn giao:** lời nhắc, model sinh, tỷ lệ giữ lại.
6. **Theo dõi:** lối nói lặp lại của model gốc.

**Hay hỏng:** cùng model vừa sinh vừa chấm; tiếng Việt dịch máy cứng; lỗi của model lớn được dạy lại cho model nhỏ.

## Huấn luyện

### 9. Tinh chỉnh LoRA

1. **Chuẩn bị:** bộ ca, mốc prompt tốt nhất, dữ liệu mục 7, đúng mẫu hội thoại của model.
2. **Bắt đầu từ:** [unslothai/unsloth](../25-model-adaptation-post-training/README.md#unsloth) hoặc [hiyouga/LlamaFactory](../25-model-adaptation-post-training/README.md#llamafactory); nền [huggingface/peft](../25-model-adaptation-post-training/README.md#peft) với [huggingface/trl](../25-model-adaptation-post-training/README.md#trl). Gợi ý của Unsloth: [1–3 lượt dữ liệu, tốc độ học bắt đầu 2e-4 rồi thử thấp hơn, chạy thử 60 bước trước](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide).
3. **Làm:** cho học thuộc 10 mẫu để thử đường ống → chạy ngắn → chỉnh hạng LoRA; [hạng cao hơn học được nhiều hơn nhưng nhiều tham số hơn](https://huggingface.co/docs/peft/main/en/developer_guides/lora) → theo dõi tập kiểm **và** đọc câu sinh ra → chạy 3 hạt giống.
4. **Đạt khi:** hơn mốc vượt dao động; không tệ đi ở khả năng chung; bản đã gộp cho cùng kết quả với bản chưa gộp.
5. **Bàn giao:** adapter, cấu hình, dữ liệu, thẻ model, giấy phép model gốc.
6. **Theo dõi:** model gốc mới có làm bản tinh chỉnh thừa không.

**Hay hỏng:** sai mẫu hội thoại hoặc thiếu dấu kết thúc nên nói mãi; lỗi huấn luyện về 0 là học vẹt; gộp trên model đã lượng tử hóa làm lệch kết quả.

### 10. Huấn luyện theo sở thích và phần thưởng

1. **Chuẩn bị:** đã qua mục 9; hàm chấm hoặc cặp tốt hơn, kém hơn đáng tin.
2. **Bắt đầu từ:** cặp so sánh với [huggingface/trl](../25-model-adaptation-post-training/README.md#trl). Có đáp án kiểm bằng mã và nhiều máy: [verl-project/verl](../25-model-adaptation-post-training/README.md#verl) hoặc [OpenRLHF/OpenRLHF](../25-model-adaptation-post-training/README.md#n2-openrlhf).
3. **Làm:** tấn công thử hàm thưởng trước: câu dài, câu nịnh, câu rỗng có được điểm không → chạy nhỏ → **đọc** câu sinh ra mỗi mốc → dừng khi điểm thưởng tăng mà bộ ca không tăng.
4. **Đạt khi:** hơn trên bộ ca giữ lại, không dài dòng thêm, không nịnh.
5. **Bàn giao:** hàm thưởng có test, đường cong, ví dụ lỗi.
6. **Theo dõi:** hành vi lạ khi dùng thật.

**Hay hỏng:** model học lừa hàm chấm; cặp so sánh khác nhau chủ yếu ở độ dài; tốn máy cho việc prompt giải được.

### 11. Model nhỏ chuyên một việc

1. **Chuẩn bị:** việc hẹp: phân loại, rút trường, định tuyến; số lượt gọi mỗi ngày.
2. **Bắt đầu từ:** phân loại tuyến tính trên vector câu, hoặc [huggingface/transformers](../08-awesome-lists-learning/README.md#6c513-mô-hình-ai--huấn-luyện) với model cỡ BERT; tiếng Việt: [VinAIResearch/PhoBERT](../18-vietnam-community/README.md#ch-phobert).
3. **Làm:** gắn nhãn vài trăm mẫu → huấn luyện vài phút → so với LLM: đúng, trễ, giá → ca kém tự tin mới đẩy lên LLM.
4. **Đạt khi:** đúng tương đương trong phần nó tự nhận, rẻ và nhanh hơn rõ.
5. **Bàn giao:** ngưỡng tự tin, ma trận nhầm.
6. **Theo dõi:** tỷ lệ đẩy lên, nhóm nhãn mới.

**Hay hỏng:** gọi LLM lớn cho việc 5 nhãn, một triệu lượt mỗi ngày; không có nhãn "khác".

### 12. Quản phiên bản và phát hành

1. **Chuẩn bị:** coi model, tokenizer, mẫu hội thoại, prompt, máy phục vụ là **một** gói phiên bản.
2. **Bắt đầu từ:** [mlflow/mlflow](../07-eval-observability/README.md#ch-mlflow) ghi thí nghiệm và kho model.
3. **Làm:** mỗi lần chạy lưu dữ liệu, cấu hình, mã, kết quả → chạy bóng cạnh bản cũ → mở 5% → tăng khi số đạt → giữ bản cũ sẵn để lùi. Thẻ model theo [mẫu của Hugging Face](https://huggingface.co/docs/hub/model-cards).
4. **Đạt khi:** dựng lại được bản đang chạy từ đầu; lùi trong vài phút.
5. **Bàn giao:** thẻ model: dùng cho gì, không dùng cho gì, yếu ở đâu.
6. **Theo dõi:** chất lượng theo thời gian, phân bố đầu vào.

**Hay hỏng:** `model_cuoi_v2_that.bin`; đổi prompt mà không đổi phiên bản; bỏ máy của bản cũ trước khi bản mới ổn.

**Cần người quyết:** dùng dữ liệu khách hàng để huấn luyện, công bố trọng số.

## Nguồn và giới hạn

vLLM, llama.cpp, PEFT, Unsloth, OpenAI và Hugging Face đọc ngày 27/12/2026; phần cuối trang LoRA của PEFT chưa đọc. Bảng dung lượng của llama.cpp chỉ đo một dòng model. Trang MLCommons không nêu ngưỡng độ trễ nên không dẫn. Các mốc 20 câu, 5%, 3 hạt giống là đề xuất. Phần "Hay hỏng" là kinh nghiệm tổng hợp, chưa đo. Chi tiết công cụ: [mục 25](../25-model-adaptation-post-training/README.md), [mục 10](../10-local-llm-rag-memory/README.md).
