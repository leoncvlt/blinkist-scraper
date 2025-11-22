# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based web scraper for Blinkist.com that automates the downloading of book summaries and audio using Selenium with Chrome WebDriver. The script scrapes book metadata, chapter content, and optional audio files, then generates formatted output in HTML, EPUB, and optionally PDF formats.

## Commands

### Setup and Installation

```bash
# Using Poetry (preferred)
poetry install --no-dev

# Using pip
pip install -r requirements.txt
```

### Running the Scraper

```bash
# Basic usage (scrapes all books)
python -m blinkistscraper <email> <password>

# Run from blinkistscraper directory
cd blinkistscraper
python -m blinkistscraper <email> <password>

# Common development options
python -m blinkistscraper <email> <password> --verbose         # Enable debug logging
python -m blinkistscraper <email> <password> --headless        # Run in headless mode
python -m blinkistscraper --no-scrape                          # Process existing JSON dumps only (no credentials needed)

# Scrape specific book
python -m blinkistscraper <email> <password> --book "https://www.blinkist.com/en/books/..."

# Download audio
python -m blinkistscraper <email> <password> --audio --concat-audio --embed-cover-art
```

### Testing Output Generation

```bash
# Process existing dumps without re-scraping
python -m blinkistscraper --no-scrape
```

### External Dependencies

The following external tools must be installed and available in PATH for certain features:

- **Google Chrome**: Required for all scraping operations
- **ChromeDriver**: Auto-installed by the script, but can be manually specified with `--chromedriver`
- **ffmpeg**: Required for audio concatenation (`--concat-audio`)
- **wkhtmltopdf**: Required for PDF generation (`--create-pdf`)

## Architecture

### Module Structure

- **`blinkistscraper/__main__.py`**: Entry point and CLI argument parser. Contains main scraping orchestration logic, coordinating between scraper and generator modules.
- **`blinkistscraper/scraper.py`**: Selenium WebDriver automation for Blinkist. Handles login, navigation, cookie management, book metadata extraction from the API, chapter content scraping, and audio file downloading.
- **`blinkistscraper/generator.py`**: Output file generation. Creates HTML (using templates), EPUB (via ebooklib), PDF (via wkhtmltopdf), and handles audio concatenation/tagging with ffmpeg.
- **`blinkistscraper/utils.py`**: Helper functions for file path generation, name sanitization, and JSON handling.
- **`blinkistscraper/logger.py`**: Logging configuration and utilities.

### Scraping Flow

1. **Driver Initialization** (`initialize_driver` in scraper.py): Creates Chrome WebDriver with anti-detection measures (user agent override, automation flag removal) and optional uBlock extension
2. **Login** (`login` in scraper.py): Handles authentication with cookie persistence (cookies.pkl), captcha detection/waiting, and session management
3. **Book Discovery**: Three modes:
   - Full scrape: Get all categories → books per category → uncategorized books
   - Single book: Direct URL scraping (`--book`)
   - Daily book: Free daily book URL discovery (`--daily-book`)
4. **Data Extraction** (`scrape_book_data`):
   - Navigate to book reader page
   - Extract book ID from DOM
   - Fetch complete metadata from Blinkist API (`https://api.blinkist.com/v4/books/{book_id}`)
   - Scrape chapter content from reader page DOM if not in API response
   - Save JSON dump to `dump/` folder
5. **Audio Scraping** (`scrape_book_audio`, if `--audio` flag):
   - Use selenium-wire to intercept audio endpoint requests
   - Capture headers from first audio request
   - Build subsequent requests for all chapters using captured headers
   - Download .m4a files using urllib (not requests, to avoid Cloudflare captcha)
6. **Output Generation**: HTML from templates with token replacement (`{key}` → value), EPUB via ebooklib, PDF via wkhtmltopdf wrapper, audio concatenation via ffmpeg

### Template System

The `templates/` folder contains:
- **`book.html`**: Main book template with `{key}` tokens replaced by JSON metadata
- **`chapter.html`**: Chapter template, iterated for each chapter
- **`epub.css`**: Styling for EPUB output

Special token `{__chapters__}` in book.html is replaced with all rendered chapters.

### Data Flow

```
Blinkist Website → Selenium (scraper.py) → JSON dumps (dump/*.json) → generator.py → Output files (books/)
                                                                      ↓
                                                           HTML/EPUB/PDF/Audio
```

Output structure: `books/{category}/{title} - {author}/`

### Key Implementation Details

- **Anti-bot measures**: User agent spoofing, navigator.webdriver override, w3c: false for cookie handling, optional uBlock for ad blocking
- **Captcha handling**: Manual solving with 60-second timeout at login
- **Cookie persistence**: Stored in `cookies.pkl` to avoid repeated logins
- **Error resilience**: Checks for existing dumps/files before re-downloading, detects subscription upgrade redirects
- **Audio processing**: selenium-wire request interception, gzip-compressed API responses, ffmpeg metadata tagging

### Common Development Patterns

When modifying scraping logic:
- Always check if data already exists before scraping (see `scraped_audio_exists`, dump file checks)
- Use `log.debug()` for detailed flow, `log.info()` for major steps, `log.warning()` for non-critical issues
- Return tuples indicating both data and whether it was from cache when appropriate
- Sanitize user-facing strings (book titles, authors) via `utils.sanitize_name()` before using in file paths

When adding new output formats:
- Follow the pattern in generator.py: accept book_json_or_file, call `get_or_read_json()`, check existence, log, generate
- Use `get_book_pretty_filepath()` and `get_book_pretty_filename()` for consistent file naming
- Template-based generation should use token replacement pattern: `{key}` → `str(book_json[key])`

## Important Notes

- The script requires a **premium Blinkist account** for full functionality (free accounts limited to daily book)
- Scraping is subject to Blinkist's rate limiting and captcha challenges
- Long file paths (>260 chars on Windows) can cause issues with ffmpeg; code includes commented fallback for shorter filenames
- Selenium version is pinned to 3.x (selenium-wire compatibility)
- The script persists login cookies in `cookies.pkl` - this file should not be committed to version control
