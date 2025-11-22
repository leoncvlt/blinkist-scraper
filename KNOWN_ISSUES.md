# Known Issues & Limitations

This document tracks known bugs, limitations, and workarounds for the blinkist-scraper.

## Critical Issues

### 🔴 Captcha Blocking (#63)

**Status:** CRITICAL - Affects most users
**Reported:** 2024-01-13
**Issue:** https://github.com/leoncvlt/blinkist-scraper/issues/63

**Description:**
Blinkist has significantly strengthened their anti-bot measures. The automated browser is frequently detected and blocked with a captcha challenge, even with stealth measures like uBlock and automation flags disabled.

**Impact:**
- Login flow often fails
- Scraping multiple books triggers captcha
- Headless mode almost always triggers captcha

**Workarounds:**
1. Use `--daily-book` mode (single book less likely to trigger)
2. Run without `--headless` to solve captchas manually
3. Use `--no-scrape` mode with existing dumps
4. Increase `--cooldown` between books (e.g., 60 seconds)
5. Consider captcha-solving services (2captcha, anti-captcha) - **not implemented**

**Potential Fixes:**
- Integrate undetected-chromedriver
- Add 2captcha/anti-captcha API support
- Implement more realistic browsing patterns
- Use residential proxies

---

### 🔴 Selenium 3.x Compatibility

**Status:** CRITICAL - Outdated dependency
**Impact:** Compatibility issues with newer Chrome versions

**Description:**
The project uses Selenium 3.141.0 (released 2018), while Selenium 4.x is current (2021+).

**Consequences:**
- Deprecated API usage
- Compatibility issues with Chrome 115+
- Missing modern Selenium features

**Workarounds:**
- `chromedriver-autoinstaller` handles version matching
- Downgrade Chrome if necessary

**Fix:** Upgrade to Selenium 4.x (requires code changes)

---

## High Priority Issues

### 🟠 Renderer Timeouts (#58)

**Status:** HIGH - Common error
**Issue:** https://github.com/leoncvlt/blinkist-scraper/issues/58

**Description:**
"Timed out receiving message from renderer" errors occur during scraping.

**Causes:**
- Slow network connection
- ChromeDriver incompatibility
- Page load failures
- Memory issues

**Workarounds:**
1. Increase timeout values (currently hardcoded)
2. Run with `--no-headless`
3. Reduce concurrent operations

**Potential Fix:** Add configurable timeouts, implement retry logic

---

### 🟠 Audio Download Failures (#54)

**Status:** HIGH - Premium feature
**Issue:** https://github.com/leoncvlt/blinkist-scraper/issues/54

**Description:**
"Exception for audio download of blinks" - audio files fail to download or process.

**Causes:**
- Premium account required
- Changed audio URL format
- ffmpeg issues
- Network timeouts

**Workarounds:**
1. Ensure Premium account is active
2. Install ffmpeg: `brew install ffmpeg`
3. Skip audio: don't use `--audio` flag

---

### 🟠 Parsing Errors (#56, #55)

**Status:** HIGH - Data corruption
**Issue:** https://github.com/leoncvlt/blinkist-scraper/issues/56

**Description:**
"String/NoneType errors" during JSON parsing - missing or null fields cause crashes.

**Root Cause:**
- No validation of API responses
- Direct dictionary access without `.get()`
- Assumption that all fields are present

**Status:** **PARTIALLY FIXED**
- ✅ Added safe `.get()` calls in `generator.py`
- ✅ Added fallbacks for missing fields
- ✅ Improved chapter validation
- 🚧 More validation needed in scraper.py

---

## Medium Priority Issues

### 🟡 Windows MAX_PATH Limitation

**Status:** MEDIUM - Platform-specific
**Affected:** Windows users only

**Description:**
Windows has a 260-character path limit by default, causing failures for books with long titles/authors.

**Workarounds:**
1. Enable long paths in Windows 10/11:
   ```powershell
   New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
   ```
2. Use shorter category names
3. Script attempts UNC path prefix (`\\?\`) for long paths

**Code:** See `utils.get_book_pretty_filepath()`

---

### 🟡 No Books Scraped (Vague Reports #61, #60, #57)

**Status:** MEDIUM - Multiple causes
**Issues:** #61, #60, #57

**Description:**
Users report "script doesn't work" or "no books scraped" without details.

**Common Causes:**
1. Captcha blocking (see above)
2. Invalid credentials
3. Free account (not Premium)
4. Network issues
5. Selenium/Chrome version mismatch

**Troubleshooting Steps:**
1. Run with `--verbose` for detailed logs
2. Check credentials in `.env`
3. Verify Premium account status
4. Test with `--daily-book` first
5. Update Chrome and dependencies

---

## Low Priority / By Design

### 🟢 Default Output Formats

**Status:** LOW - Design decision
**Code:** `__main__.py` lines 171, 177

**Description:**
`--create-html` and `--create-epub` default to `True`, user cannot disable them.

**Impact:** Always generates both formats, even if only one is desired

**Workaround:** Manually delete unwanted files

**Potential Fix:** Change defaults to `default=False` and add `store_true` action

---

### 🟢 Cookies in Git

**Status:** LOW - Privacy concern
**Code:** `.gitignore` already includes `*.pkl`

**Description:**
Login cookies stored in `cookies.pkl` could expose session tokens if committed.

**Status:** **FIXED**
- ✅ `cookies.pkl` already in `.gitignore`
- ✅ No risk if `.gitignore` is respected

---

## Testing Limitations

### ⚠️ No Premium Account Available

**Impact:** Cannot test:
- Audio download features
- Premium-only books
- Full library scraping

**Workarounds:**
- Use `--no-scrape` with mock data
- Use `--daily-book` for basic testing
- Test with free account credentials

---

### ⚠️ No Automated Selenium Tests

**Status:** Test coverage limitation

**Issue:** Selenium requires complex mocking, not yet implemented.

**Impact:**
- `scraper.py` has minimal test coverage
- Login flow not automatically tested
- Browser automation not validated

**Future Work:**
- Add selenium-mock or similar
- Create integration tests with headless Chrome
- Add GitHub Actions workflow with Chrome

---

## Improvement Opportunities

### Performance Enhancements

1. **Parallel Processing**: Scrape multiple books concurrently
2. **Caching**: Cache API responses to avoid re-fetching
3. **Incremental Updates**: Only scrape new/changed books

### Code Quality

1. **Type Hints**: Add Python type annotations throughout
2. **Docstrings**: Complete documentation for all functions
3. **Error Messages**: More descriptive error messages for users
4. **Logging**: Structured logging with different levels

### Feature Additions

1. **Resume Capability**: Save progress and resume interrupted scrapes
2. **Export Formats**: Add Markdown, plain text exports
3. **Search**: Search within downloaded books
4. **Library Management**: Organize, tag, search books

---

## How to Report Issues

When reporting issues, please include:

1. **Version Information:**
   ```bash
   python --version
   google-chrome --version
   pip list | grep selenium
   ```

2. **Full Command:**
   ```bash
   python -m blinkistscraper --verbose --daily-book --create-epub
   ```

3. **Log Output:** Run with `--verbose` and include full output

4. **Environment:**
   - OS: macOS 14.0, Windows 11, Ubuntu 22.04, etc.
   - Premium account: Yes/No
   - Virtual environment: Yes/No

5. **Reproduction Steps:** Minimal steps to reproduce the issue

---

**Last Updated:** 2025-11-22
**Project Version:** 1.0.0
**Maintainers:** See CONTRIBUTORS.md
