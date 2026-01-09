---
description: Create Invitation Maker with Visual Config Tool - Phase 2 Architect
---
# Invitation Full App

Build a Hybrid Invitation Generator with HTML visual config and Python engine.

## Deliverables
- `setup_coordinate.html` - Visual drag-drop config tool
- `generate_invitations.py` - Batch generator engine
- `requirements.txt` - Dependencies (Pillow)

## Steps
1. Create `setup_coordinate.html`:
   - Upload Image Preview
   - Drag & Drop "Sample Text" to set X,Y coordinates
   - Inputs: Font Size, Text Color (#Hex)
   - Export button to download `config.json`
2. Create `generate_invitations.py`:
   - Read config.json, guests.csv, template.jpg
   - For each guest: draw text using config settings
   - Support custom .ttf fonts
   - Save to output/ folder
// turbo
3. Create `requirements.txt`
// turbo  
4. Test the workflow
