---
description: Quick process e-commerce product images - Phase 1 Commander
---
# Shop Image Quick

Generate a Python script to resize and add logo to product images.

## Steps
1. Ask user for:
   - Path to input folder with product images
   - Path to logo.png
   - Target size (default 1000x1000)
   - Logo position (default bottom-right)
2. Generate Python script using Pillow:
   - Resize to fit within target square
   - Add white padding (no crop)
   - Paste logo at specified corner with 20px margin
   - Save to Processed/ folder
// turbo
3. Run the generated script

## Prompt Template
```
I have a folder 'Images' containing product photos. Write a Python script (using Pillow) to:
1. Resize all images to fit within a 1000x1000 pixel square
2. IMPORTANT: Do not crop. Add white padding to fill the rest (Smart Padding)
3. Paste `logo.png` into the bottom-right corner with 20px margin
4. Save the results to a new folder named 'Processed'
```
