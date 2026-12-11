# Tách nền, làm nét và upscale GIF

Bấm đúp **Run-Assets.bat** để mở giao diện. Chọn một GIF hoặc một thư mục, chọn nơi lưu rồi bấm **Bắt đầu**. Thư mục nguồn được quét cả thư mục con. Giao diện hiện file đang xử lý, phần trăm bước hiện tại, thanh tiến độ theo số GIF và nhật ký thành công hoặc lỗi. Khi xong, bấm **Mở kết quả**.

Mỗi lượt chạy tạo thư mục riêng, giữ cấu trúc thư mục nguồn và xuất các frame PNG nền trong suốt, `animation.json` cùng `preview.html`. Mặc định upscale 2×, ngưỡng tách nền 48 và làm nét 85. Dùng tùy chọn **Nền magenta** cho nền hồng. Điều chỉnh ngưỡng nếu còn viền màu hoặc mất chi tiết ở mép.

Chế độ dòng lệnh vẫn hỗ trợ chạy hàng loạt, ví dụ:

```bat
Run-Assets.bat -InputDir "D:\Asset Moi" -Scale 3 -Tolerance 35 -Sharpen 60
```

Giữ các file PowerShell cùng thư mục với file BAT. Công cụ dùng Windows PowerShell và System.Drawing có sẵn trên Windows.
### Chế độ AI 9 bước (CPU)

Giao diện bật sẵn chế độ AI. Lần đầu cần Internet để tải Python 3.11, các thư viện và hai model ONNX (khoảng 181 MB model) vào `%LOCALAPPDATA%\ZoomBurstAI`. Những lần sau dùng lại bộ đã cài. Sao chép toàn bộ thư mục công cụ khi chuyển máy. Bỏ chọn AI để dùng chế độ tách nền nhanh. Thêm `-AI` khi chạy BAT với tham số để chọn quy trình AI.

Mỗi khung đi qua bước 1–6: giải mã GIF theo thời lượng gốc, kết hợp chroma key với ISNet-Anime, tạo trimap cho PyMatting, phục hồi màu mép, ổn định alpha theo optical flow, rồi kiểm tra độ phủ và phần nền còn sót. Toàn bộ GIF phải qua kiểm tra trước khi chạy RealESRGAN. Nếu một khung bị chặn, xem số khung trong `qa.json` và thử điều chỉnh ngưỡng tách nền.

Trong chế độ AI, Edge Color Reconstruction xét dải mép khoảng 1–3 pixel trên ảnh nguồn, kể cả pixel đục. Công cụ ước lượng màu nền cạnh từng đoạn viền, tìm mẫu màu ở phía trong nhân vật và phục hồi những pixel có bằng chứng bị lẫn nền. Phép kiểm tra chuyển động hai chiều giúp ổn định phần hiệu chỉnh giữa các khung hình.

Bước 7–9 dùng RealESRGAN x4v3 trên CPU. Nhánh AI nhận ảnh có màu nhân vật đệm ngoài mép. Nhánh nội suy dùng RGB tuyến tính nhân alpha, sau đó công cụ kiểm tra lại màu viền ở độ phân giải xuất. Kết quả gồm PNG RGBA, atlas PNG, tọa độ từng khung và thời lượng trong `animation.json`, bản xem trước và báo cáo QA.

Để xuất ở 3×, mở **Run-Assets.bat**, bật **AI 9 bước (CPU)** và đặt **Upscale** thành **3**. Chế độ AI cũng nhận MP4, MOV, MKV, AVI và WebM khi OpenCV giải mã được codec của file.
