# Testing Guide

This document describes how to test the blinkist-scraper without a Premium account.

## Test Strategies

### 1. No-Scrape Mode (`--no-scrape`)

The safest way to test the book processing pipeline without any web scraping.

```bash
# Copy test fixtures to dump folder
cp tests/fixtures/test-book-*.json dump/

# Run in no-scrape mode (no credentials needed!)
python -m blinkistscraper --no-scrape --create-html --create-epub
```

**What this tests:**
- ✅ JSON parsing and validation
- ✅ HTML generation
- ✅ EPUB generation
- ✅ File naming and path handling
- ✅ Unicode character support
- ✅ Error handling for malformed data

**Limitations:**
- ❌ No web scraping
- ❌ No login flow
- ❌ No audio download

### 2. Daily Book Mode (`--daily-book`)

Tests real web scraping with the free daily book (works with free account!).

```bash
# Create .env file with your free Blinkist account
echo "BLINKIST_EMAIL=your-email@example.com" > .env
echo "BLINKIST_PASSWORD=your-password" >> .env

# Scrape the free daily book
python -m blinkistscraper --daily-book --create-html --create-epub --verbose
```

**What this tests:**
- ✅ Web scraping with Selenium
- ✅ Login flow (captcha may appear!)
- ✅ Cookie persistence
- ✅ Real book data from Blinkist API
- ✅ Full HTML/EPUB generation pipeline

**Limitations:**
- ⚠️ Only 1 book per day
- ⚠️ Captcha may block automated login
- ❌ No premium features (audio)

### 3. Unit Tests (`pytest`)

Automated tests for individual components.

```bash
# Install test dependencies
pip install pytest pytest-cov pytest-mock

# Run all tests
pytest

# Run with coverage
pytest --cov=blinkistscraper --cov-report=html

# Open coverage report
open htmlcov/index.html
```

**Coverage Status:**
- ✅ utils.py: 96% coverage
- 🚧 generator.py: Partial coverage
- ⏸️ scraper.py: Minimal coverage (requires Selenium mocking)

## Testing Specific Features

### Unicode Support

```bash
# Use the Unicode test fixture
cp tests/fixtures/test-book-unicode.json dump/
python -m blinkistscraper --no-scrape --create-epub

# Check output
ls -la "books/Produktivität & Zeitmanagement/"
```

### Long Filenames (Windows MAX_PATH)

```bash
# Use the long-title test fixture
cp tests/fixtures/test-book-long-title.json dump/
python -m blinkistscraper --no-scrape --create-html
```

### Error Handling

```bash
# Use malformed data to test error recovery
cp tests/fixtures/test-book-malformed.json dump/
python -m blinkistscraper --no-scrape --create-epub --verbose
```

## Testing Without Dependencies

### Without wkhtmltopdf (PDF generation)

PDF generation will be skipped automatically if wkhtmltopdf is not installed.

```bash
# Install wkhtmltopdf on macOS
brew install wkhtmltopdf

# Or skip PDF generation
python -m blinkistscraper --daily-book --create-html --create-epub
```

### Without ffmpeg (audio concatenation)

Audio features require a Premium account anyway, so this is mainly for documentation.

```bash
# Install ffmpeg on macOS
brew install ffmpeg
```

### Without Chrome

Chrome is required for web scraping. For testing without Chrome, use `--no-scrape`.

## Continuous Integration

The project includes pytest configuration for CI/CD:

```yaml
# Example GitHub Actions workflow
- name: Run tests
  run: |
    pip install -r requirements.txt
    pip install pytest pytest-cov
    pytest --cov=blinkistscraper --cov-report=xml

- name: Upload coverage
  uses: codecov/codecov-action@v3
```

## Common Issues

### Captcha Blocking

**Problem:** Blinkist shows captcha during automated login

**Solutions:**
1. Use `--daily-book` and solve captcha manually when it appears
2. Run without `--headless` to see the browser
3. Use `--no-scrape` mode to avoid web scraping entirely

### ChromeDriver Version Mismatch

**Problem:** ChromeDriver fails to start or has compatibility issues

**Solutions:**
1. Script auto-downloads correct version via `chromedriver-autoinstaller`
2. Manually download from https://chromedriver.chromium.org/downloads
3. Use `--chromedriver /path/to/chromedriver`

### Import Errors

**Problem:** `ModuleNotFoundError` when running tests

**Solution:**
```bash
# Make sure you're in the virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Best Practices

1. **Always use a test account** - Don't use your main Blinkist credentials
2. **Start with --no-scrape** - Validate your setup without web scraping
3. **Use --verbose** - Get detailed logging for debugging
4. **Check output files** - Manually inspect generated HTML/EPUB files
5. **Run tests before commits** - Ensure your changes don't break existing functionality

## Test Data Maintenance

Test fixtures in `tests/fixtures/` should be updated when:
- Blinkist API response format changes
- New required fields are discovered
- Edge cases are found in production

To create new test fixtures, use real books from `dump/` as templates.
