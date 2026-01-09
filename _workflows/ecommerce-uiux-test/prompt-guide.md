# Prompt Guide for E-commerce UI/UX Testing

## Mục Đích
Kiểm tra tự động UI/UX cho các website thương mại điện tử sử dụng browser automation.

---

## Phase 1: Quick Test (Kiểm Tra Nhanh)

### English:

I need you to perform a quick UI/UX test on this e-commerce website: `[URL]`

Use the browser_subagent to:
1. Open the website and wait for full load
2. Check for console errors (fonts, scripts, CORS issues)
3. Verify hero banner loads correctly
4. Test mobile view (375x812) - check for horizontal scroll issues
5. Open hamburger menu on mobile
6. Navigate to a product page
7. Verify "Add to Cart" buttons are visible

Report findings in categories: Critical, Major, Minor, Passed.

### Tiếng Việt:

Tôi cần bạn thực hiện kiểm tra UI/UX nhanh cho website thương mại điện tử này: `[URL]`

Sử dụng browser_subagent để:
1. Mở website và đợi load hoàn tất
2. Kiểm tra lỗi console (fonts, scripts, CORS)
3. Xác nhận hero banner hiển thị đúng
4. Test chế độ mobile (375x812) - kiểm tra lỗi cuộn ngang
5. Mở menu hamburger trên mobile
6. Điều hướng đến trang sản phẩm
7. Xác nhận nút "Thêm vào giỏ" hiển thị rõ

Báo cáo theo: Nghiêm trọng, Quan trọng, Nhỏ, Đạt.

---

## Phase 2: Full Test (Kiểm Tra Đầy Đủ)

### English:

Perform a comprehensive UI/UX audit on this e-commerce site: `[URL]`

### Visual & Performance:
- Check page load, hero banner, image loading
- Capture console errors
- Dismiss popups (cookie, promotions)

### Navigation & Search:
- Test main menu links
- Search for a product keyword
- Test category filters and sort options

### Product Journey:
- Click a product, verify details page
- Test image gallery, size selection
- Add to cart, verify cart updates

### Checkout Flow (Non-destructive):
- Navigate to checkout
- Test form validation (empty fields, invalid email)
- DO NOT complete purchase

### Mobile UX:
- Resize to 375x812
- Check responsive layout
- Test hamburger menu
- Verify touch targets (buttons not too small)

Provide detailed report with screenshots.

### Tiếng Việt:

Thực hiện kiểm tra UI/UX toàn diện cho website: `[URL]`

### Giao Diện & Hiệu Suất:
- Kiểm tra tải trang, hero banner, ảnh sản phẩm
- Thu thập lỗi console
- Đóng các popup (cookie, khuyến mãi)

### Điều Hướng & Tìm Kiếm:
- Test các link menu chính
- Tìm kiếm theo từ khóa sản phẩm
- Test bộ lọc danh mục và sắp xếp

### Hành Trình Sản Phẩm:
- Click sản phẩm, xác nhận trang chi tiết
- Test gallery ảnh, chọn size
- Thêm vào giỏ, xác nhận giỏ hàng cập nhật

### Luồng Thanh Toán (Không hoàn tất):
- Điều hướng đến checkout
- Test validation form (trống, email sai)
- KHÔNG hoàn tất thanh toán

### UX Mobile:
- Resize về 375x812
- Kiểm tra layout responsive
- Test menu hamburger
- Xác nhận vùng chạm (nút không quá nhỏ)

Báo cáo chi tiết kèm screenshot.

---

## Tham Số Cấu Hình

| Tham số       | Giá trị        | Mô tả                 |
| ------------- | -------------- | --------------------- |
| `[URL]`       | Website target | URL website cần test  |
| Mobile width  | 375px          | iPhone SE/X width     |
| Mobile height | 812px          | iPhone X height       |
| Tablet width  | 768px          | iPad width (optional) |

---

## Ví Dụ Sử Dụng

```
Test website https://example-shop.com theo Phase 1 (Quick Test)
```

```
Kiểm tra UI/UX đầy đủ cho https://my-store.vn theo Phase 2
```
