---
description: Quick generate invitation images with Pillow - Phase 1 Commander
---
# Invitation Quick

Generate a Python script to create bulk invitations from a CSV guest list.

## Steps
1. Ask user for:
   - Path to `guests.csv` (with Name column)
   - Path to `template.jpg` background image
   - Text position (X, Y coordinates)
   - Font size and color
2. Generate Python script using Pillow:
   - Load font (Arial or user-specified .ttf)
   - For each name in CSV: draw text on template
   - Save as `output/invite_{Name}.jpg`
// turbo
3. Run the generated script

## Prompt Template
```
I have a file `guests.csv` with a 'Name' column. I have a background image `template.jpg`. 
Write a Python script using Pillow to:
1. Load the font 'Arial.ttf' (size 60)
2. For each name in the CSV:
   - Open the template
   - Draw the name in Red color at position (500, 300)
   - Save as `output/invite_{Name}.jpg`
Handle Unicode characters correctly.
```
