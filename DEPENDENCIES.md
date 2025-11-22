# Dependency Check Report

**Date**: 2025-11-22
**System**: macOS (Darwin 25.0.0)

## External Dependencies

### ✅ Installed
- **Google Chrome**: `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`
- **ffmpeg**: Version 8.0 (`/opt/homebrew/bin/ffmpeg`)

### ❌ Missing
- **wkhtmltopdf**: Not installed (required for PDF generation)
  - Installation: `brew install wkhtmltopdf` (macOS)

## Python Dependencies (via venv)

| Package | Version | Status |
|---------|---------|--------|
| selenium | 3.141.0 | ✅ Installed (Note: Version 4.x available) |
| selenium-wire | 2.1.2 | ✅ Installed |
| chromedriver-autoinstaller | 0.2.2 | ✅ Installed |
| python-dotenv | 1.2.1 | ✅ Installed |
| EbookLib | 0.17.1 | ✅ Installed |
| requests | 2.32.5 | ✅ Installed |

## Recommendations

1. **Install wkhtmltopdf** for PDF generation support:
   ```bash
   brew install wkhtmltopdf
   ```

2. **Consider upgrading Selenium** to version 4.x for better compatibility:
   - Current: 3.141.0
   - Latest: 4.x
   - Breaking changes may require code updates

3. **ChromeDriver**: Managed automatically by `chromedriver-autoinstaller`

## Test Impact

- **HTML/EPUB Generation**: ✅ Fully testable
- **PDF Generation**: ⚠️ Limited (wkhtmltopdf missing)
- **Audio Processing**: ✅ Testable (ffmpeg available)
- **Web Scraping**: ✅ Testable (Chrome + chromedriver available)
