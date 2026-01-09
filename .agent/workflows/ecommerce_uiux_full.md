---
description: Comprehensive UI/UX audit for e-commerce websites
---

# E-commerce UI/UX Full Audit

Target: [USER_PROVIDED_URL]

---

## Instructions

Replace `[URL]` with the target e-commerce website URL before running.
This is a comprehensive test that covers all major e-commerce flows.

---

## Phase 1: Visual & Performance Check

1. Open browser to '[URL]'
2. Wait for page to fully load (check network idle)
3. Capture console logs - note any errors (fonts, scripts, CORS)
4. Verify Hero banner is visible and not broken
5. Check if images are loading (no placeholder/broken icons)
6. Dismiss any popups (cookie consent, promotions)

---

## Phase 2: Navigation & Search

7. Click on main menu items one by one:
   - Products / Sản phẩm
   - Categories / Danh mục
   - Sale / Khuyến mãi (if available)
   - Verify each page loads correctly
8. Find and click the Search icon
9. Type a product keyword (e.g., "shoe", "bag") in search box and submit
10. Verify search results appear with relevant products
11. Test category filter (if available) - select a category
12. Test sort dropdown - change sort order (Price low-high)

---

## Phase 3: Product Journey

13. Click on any product from listing
14. On Product Detail page, verify:
    - Product title visible
    - Price displayed correctly
    - Product images gallery works (click thumbnails)
15. Select a size/variant option (if available)
16. Click "Add to Cart" / "Thêm vào giỏ"
17. Verify cart icon updates with item count
18. Click cart icon to view cart
19. Verify product appears in cart with correct info

---

## Phase 4: Checkout Flow (Non-destructive)

20. Click "Checkout" / "Thanh toán" or proceed to checkout
21. Verify checkout form appears with fields:
    - Name, Email, Phone, Address
22. Test form validation:
    - Try submit with empty fields - check error messages
    - Enter invalid email format - check validation
23. DO NOT complete actual purchase - stop here

---

## Phase 5: Mobile UX Deep Dive

24. Resize browser to 375x812 (iPhone size)
25. Verify no horizontal scroll on main content
26. Test hamburger menu opens/closes properly
27. Navigate to a product page in mobile view
28. Verify "Add to Cart" button is easily tappable (not too small)
29. Test bottom navigation bar if present
30. Scroll through page - check for sticky header behavior

---

## Phase 6: Footer & Trust Elements

31. Scroll to footer
32. Verify footer links work:
    - About Us
    - Contact
    - Privacy Policy
33. Check for trust badges (payment icons, security seals)
34. Verify social media links (if present)

---

## Final Report

Summarize findings in these categories:
- **🔴 Critical Issues**: Broken functionality, crashes, blocked flows
- **🟠 Major Issues**: Poor UX, confusing navigation, slow load
- **🟡 Minor Issues**: Visual glitches, font errors, console warnings
- **🟢 Passed**: Features working correctly

Include screenshots of any issues found.
Provide recommendations for improvements.
