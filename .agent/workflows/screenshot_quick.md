---
description: Quick take website screenshots with Puppeteer - Phase 1 Commander
---
# Screenshot Quick

Generate a Node.js script to batch capture website screenshots.

## Steps
1. Ask user for path to `urls.txt` (one URL per line)
2. Generate Node.js script using Puppeteer:
   - Visit each URL
   - Wait 3 seconds for page load
   - Take full page screenshot
   - Save as `screenshots/domain-name.png`
// turbo
3. Install dependencies (npm install puppeteer)
// turbo
4. Run the generated script

## Prompt Template
```
I have a list of URLs in `urls.txt`. Write a Node.js script using Puppeteer to:
1. Visit each URL
2. Wait 3 seconds for the page to load
3. Take a Full Page Screenshot
4. Save as 'domain-name.png' in the `screenshots` folder
```
