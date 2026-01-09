---
description: Quick merge Excel files without GUI - Phase 1 Commander
---
# Excel Merge Quick

Generate a Python script to merge Excel files from a folder.

## Steps
1. Ask user for input folder path containing Excel files
2. Generate Python script with the following logic:
   - Use Pandas to read all .xlsx/.xls files
   - Skip temporary files (~$*)
   - Add Source_File column
   - Concatenate all DataFrames
   - Save to Master_Report.xlsx
// turbo
3. Run the generated script

## Prompt Template
```
I have a folder '[INPUT_FOLDER]' containing Excel files (.xlsx) with identical columns. 
Write a Python script using Pandas to:
1. Iterate through all .xlsx files (skipping temporary files starting with ~$)
2. Read each file into a DataFrame
3. Add a new column 'Source_File' containing the filename
4. Concatenate them all into one DataFrame
5. Save the result to 'Master_Report.xlsx'
```
