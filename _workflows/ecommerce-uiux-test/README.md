# E-commerce UI/UX Test Workflow

Công cụ kiểm tra UI/UX tự động cho các website thương mại điện tử.

## 📌 Tổng Quan

| Mục          | Chi tiết                      |
| ------------ | ----------------------------- |
| **Loại**     | Browser Automation Testing    |
| **Công cụ**  | Antigravity browser_subagent  |
| **Mục tiêu** | Bất kỳ website e-commerce nào |

## 🚀 Cách Sử Dụng

### Quick Test (5-10 phút)
```
/ecommerce_uiux_quick https://your-shop.com
```

### Full Test (15-30 phút)
```
/ecommerce_uiux_full https://your-shop.com
```

## 📋 Checklist Kiểm Tra

### Phase 1: Visual & Performance
- [ ] Trang load đầy đủ
- [ ] Hero banner hiển thị
- [ ] Không có lỗi console nghiêm trọng
- [ ] Ảnh sản phẩm load đúng

### Phase 2: Navigation
- [ ] Menu chính hoạt động
- [ ] Tìm kiếm hoạt động
- [ ] Bộ lọc/sắp xếp hoạt động

### Phase 3: Product Journey
- [ ] Trang chi tiết sản phẩm đúng
- [ ] Gallery ảnh hoạt động
- [ ] Thêm giỏ hàng thành công

### Phase 4: Checkout
- [ ] Form validation hoạt động
- [ ] Lỗi khi bỏ trống trường bắt buộc

### Phase 5: Mobile UX
- [ ] Không cuộn ngang (375x812)
- [ ] Menu hamburger hoạt động
- [ ] Nút bấm đủ to

## 📁 Cấu Trúc Folder

```
ecommerce-uiux-test/
├── prompt-guide.md    # Hướng dẫn prompt EN/VN
├── README.md          # File này
└── samples/           # Báo cáo mẫu (optional)
```

## 📝 Output Mẫu

Báo cáo sẽ phân loại:
- **🔴 Critical**: Lỗi nghiêm trọng, chặn luồng
- **🟠 Major**: UX kém, khó sử dụng
- **🟡 Minor**: Lỗi nhỏ, visual glitch
- **🟢 Passed**: Hoạt động tốt

## 🔗 Related Workflows

- `.agent/workflows/ega_sneaker_test.md` - Ví dụ test EGA Sneaker
