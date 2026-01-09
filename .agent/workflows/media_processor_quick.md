---
description: Quick resize and watermark images - Phase 1 Commander
---
# Media Processor Quick

Generate a Python script to batch resize images and add watermark.

## Steps
1. Ask user for:
   - Path to input folder with images
   - Path to watermark.png
   - Target size (default 1000x1000)
   - Watermark opacity (default 50%)
2. Generate Python script using Pillow:
   - Resize to target size with white padding (keep aspect ratio)
   - Paste watermark in center with opacity
   - Save to output/ folder
// turbo
3. Run the generated script

## Prompt Template
```
I have a folder named `input` containing varied product images (JPG, PNG). I also have a `watermark.png` file.

Write a robust Python script using **Pillow** to process these images:

1.  **Smart Resize:** Resize every image to fit within a **1000x1000** pixel canvas without cropping.
    -   Maintain original aspect ratio.
    -   Fill any empty space with a **white background**.
    -   Ensure the final output is exactly 1000x1000.

2.  **Watermark:**
    -   Overlay `watermark.png` in the **center** of the image.
    -   **Auto-scale:** If the watermark is larger than 30% of the canvas width, resize it down to 30% width (maintain aspect ratio) to ensuring it doesn't cover the product.
    -   Apply **50% opacity** to the watermark.

3.  **Output:** Save processed images to an `output` folder as JPG (quality=90). Handle RGBA to RGB conversion correctly if needed.

Print a progress log (e.g., 'Processed 1/50...').
```
