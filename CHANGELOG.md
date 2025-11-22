# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Environment variable support via python-dotenv (.env file)
- Comprehensive unit test suite for utils.py (96% coverage)
- Test fixtures for no-scrape mode testing
- pytest configuration with markers and coverage reporting
- SETUP.md with detailed installation instructions
- TESTING.md with testing strategies and guides
- KNOWN_ISSUES.md documenting bugs and workarounds
- DEPENDENCIES.md with system dependency report
- tests/README.md with test documentation
- CHANGELOG.md (this file)
- CLAUDE.md project documentation

### Changed
- Improved error handling in generator.py with safe .get() calls
- Added fallbacks for missing JSON fields (id, category, about_the_book)
- Improved chapter validation to skip malformed chapters
- Fixed language code extraction in EPUB generation
- Switched from absolute to relative imports throughout codebase
- Updated .gitignore with macOS and test output patterns
- Enhanced utils.get_book_pretty_filepath() with category fallback

### Fixed
- KeyError when book JSON missing 'id' field (#FIXED)
- KeyError when book JSON missing 'category' field (#FIXED)
- KeyError when book JSON missing 'about_the_book' field (#FIXED)
- Crash when chapters have missing title or content (#FIXED)
- Import errors due to absolute imports (#FIXED)

### Development
- Added pytest, pytest-cov, pytest-mock to dev dependencies
- Created test fixtures for various edge cases (Unicode, long paths, malformed data)
- Set up pytest with proper configuration and markers

## [1.0.0] - Prior to 2025-11-22

### Features
- Web scraping from Blinkist using Selenium
- Automated ChromeDriver installation
- Cookie-based session persistence
- HTML, EPUB, and PDF output generation
- Audio download and concatenation (Premium)
- Category-based filtering
- Multiple scraping modes (single book, daily book, category, full library)
- Cooldown between requests to avoid rate limiting
- Cover image download and embedding
- German and English language support

### Known Issues
- Captcha blocking during automated login (#63)
- Selenium 3.x compatibility issues
- Renderer timeouts (#58)
- Audio download failures (#54)
- Parsing errors with missing fields (#56, #55)
- Vague "doesn't work" reports (#61, #60, #57)

## Version History

- **1.0.0** - Original release by leoncvlt
- **1.0.1** (Unreleased) - Testing improvements and bug fixes (2025-11-22)

---

## Notes for Contributors

When updating this changelog:
1. Add new entries under `[Unreleased]`
2. Group changes by: Added, Changed, Deprecated, Removed, Fixed, Security
3. Keep a link to relevant GitHub issues
4. Move `[Unreleased]` to new version number on release
5. Update version in pyproject.toml simultaneously
