---
description: Create full Excel Merge Desktop App with GUI - Phase 2 Architect
---
# Excel Merge Full App

Build a complete Excel Merge Desktop Application with Tkinter GUI.

## Deliverables
- `setup_gui.py` - Main application with GUI
- `run.bat` - Windows launcher
- `run.sh` - macOS launcher
- `requirements.txt` - Dependencies (pandas, openpyxl, xlrd)

## Steps
1. Create `setup_gui.py` with Tkinter GUI:
   - Input Folder selector (Browse button)
   - Output Filename field (default: Merge_Result.xlsx)
   - Big green "Merge Files" button
   - Progress Bar and Status Label
2. Implement logic:
   - Find all .xlsx/.xls files
   - Read each into Pandas DataFrame
   - Add Source_File column
   - pd.concat all DataFrames
   - Save to output path
   - Error handling for locked files
// turbo
3. Create `run.bat` with auto-install dependencies
// turbo
4. Create `run.sh` for macOS
// turbo
5. Create `requirements.txt`
// turbo
6. Test the application
