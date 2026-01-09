---
description: Create Media Processor with Visual Watermark Config - Phase 2 Architect
---
# Media Processor Full App

Build a Hybrid E-commerce Image Processor with HTML config and Python engine.

## Deliverables
- `setup_watermark.html` - Visual watermark positioning tool
- `process_images.py` - Batch processor engine
- `config.json` - Sample configuration

## Steps
1. Create `setup_watermark.html`:
   - Upload Base Image and Watermark preview
   - Drag & Drop watermark to set X,Y coordinates
   - Sliders: Opacity (0-100%), Scale (0-100%)
   - Export button to download `config.json`
2. Create `process_images.py`:
   - Read config.json
   - Process all images in input/ folder:
     - Resize to 1000x1000 with smart padding
     - Resize watermark based on Scale
     - Apply watermark at (X,Y) with Opacity
   - Save to output/ folder
// turbo
3. Create sample `config.json`
// turbo
4. Test the workflow
