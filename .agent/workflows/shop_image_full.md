---
description: Create E-commerce Image Processor Desktop App - Phase 2 Architect
---
# Shop Image Full App

Build E-commerce Image Processor Desktop Application with Tkinter GUI.

## Deliverables
- `shop_images.py` - Main application
- `run.bat` / `run.sh` - Launchers

## Steps
1. Create `shop_images.py` with Tkinter GUI:
   - Input Folder selector (Browse)
   - Logo File selector (Browse)
   - Target Size input (default 1000px)
   - Position dropdown (Top-Left, Top-Right, Bottom-Left, Bottom-Right, Center)
   - Big green "Run Batch Processing" button
   - Progress Bar and Status Label
2. Implement logic:
   - Create white canvas of TargetSize x TargetSize
   - Resize source image to fit (maintain aspect ratio)
   - Paste centered on canvas
   - Resize logo if too big (max 20% of canvas)
   - Paste logo at selected position with 20px padding
   - Save to InputFolder/Processed/
// turbo
3. Create `run.bat` with auto-install
// turbo
4. Create `run.sh` for macOS
// turbo
5. Test the application
