# Prompt Guide for Media Processor

## Phase 1: 

### English:

I have a folder named 
input
  containing varied product images (JPG, PNG). I also have a 
watermark.png
  file.

Write a robust Python script using Pillow to process these images:

1. Smart Resize: Resize every image to fit within a 1000x1000 pixel canvas without cropping.
Maintain original aspect ratio.
Fill any empty space with a white background.
Ensure the final output is exactly 1000x1000.

2. Watermark:
Overlay watermark.png in the center of the image.
Auto-scale: If the watermark is larger than 30% of the canvas width, resize it down to 30% width (maintain aspect ratio) to ensuring it doesn't cover the product.
Apply 50% opacity to the watermark.

3. Output: Save processed images to an @custom_output folder as JPG (quality=90). Handle RGBA to RGB conversion correctly if needed.
Print a progress log (e.g., 'Processed 1/50...').

### Vietnamese:

Tôi có một thư mục tên là 'input' chứa các hình ảnh sản phẩm đa dạng (JPG, PNG) và một tệp 'watermark.png'.

Hãy viết một script Python mạnh mẽ sử dụng thư viện Pillow để xử lý các hình ảnh này theo các yêu cầu sau:

1. Thay đổi kích thước thông minh (Smart Resize):
- Thay đổi kích thước mọi hình ảnh để nằm gọn trong khung hình 1000x1000 pixel mà không bị cắt xén (no cropping).
- Giữ nguyên tỷ lệ khung hình gốc (maintain aspect ratio).
- Lấp đầy các khoảng trống bằng nền trắng (white background).
- Đảm bảo hình ảnh đầu ra cuối cùng có kích thước chính xác là 1000x1000.

2. Đóng dấu bản quyền (Watermark):
- Chèn 'watermark.png' vào chính giữa hình ảnh.
- Tự động điều chỉnh kích thước (Auto-scale): Nếu watermark rộng hơn 30% chiều rộng của khung hình (canvas), hãy thu nhỏ nó xuống mức 30% chiều rộng (vẫn giữ nguyên tỷ lệ) để không che lấp sản phẩm.
- Áp dụng độ trong suốt (opacity) 50% cho watermark.

3. Xuất dữ liệu:
- Lưu các hình ảnh đã xử lý vào thư mục 'output' dưới định dạng JPG (chất lượng/quality=90).
- Xử lý chuyển đổi hệ màu từ RGBA sang RGB một cách chính xác nếu cần thiết.
- In nhật ký tiến độ ra màn hình (Ví dụ: 'Processed 1/50...').

## Phase 2: 

### English:


### Vietnamese:
