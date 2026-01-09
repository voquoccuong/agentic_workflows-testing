---
description: Create Batch Website Screenshot Tool - Phase 2 Architect
---
# Screenshot Full App

Build a complete Batch Website Screenshot Tool with Puppeteer.

## Deliverables
- `screenshot_advanced.js` - Main script
- `package.json` - Project config
- `run.bat` / `run.sh` - Launchers

## Steps
1. Create `screenshot_advanced.js`:
   - Read URLs from `urls.txt`
   - Use Puppeteer with headless Chrome
   - Smart Wait: networkidle0 (500ms no network)
   - Viewport: 1920x1080
   - Full page capture with lazy-load trigger
   - Optional: Process 3 URLs concurrently
   - Error handling: log failures to error_log.txt
2. Create `package.json` with puppeteer dependency
// turbo
3. Create `run.bat` (install deps + run)
// turbo
4. Create `run.sh` for macOS
// turbo
5. Test with sample URLs
