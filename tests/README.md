# Blinkist Scraper - Test Suite

This directory contains comprehensive tests for the blinkist-scraper project.

## Running Tests

```bash
# Activate virtual environment
source venv/bin/activate

# Run all tests
pytest

# Run with coverage report
pytest --cov=blinkistscraper --cov-report=html

# Run specific test categories
pytest -m unit          # Unit tests only
pytest -m integration   # Integration tests only
pytest -m "not slow"    # Skip slow tests
```

## Test Structure

```
tests/
├── __init__.py
├── conftest.py              # Shared fixtures
├── fixtures/                # Test data
│   ├── test-book-*.json    # Mock book data
│   └── templates/          # Template files for testing
├── test_utils.py           # Tests for utility functions
└── test_generator.py       # Tests for HTML/EPUB generation
```

## Test Markers

Tests are categorized using pytest markers:

- `@pytest.mark.unit`: Unit tests (fast, no external dependencies)
- `@pytest.mark.integration`: Integration tests (may require Chrome, etc.)
- `@pytest.mark.slow`: Slow tests (network requests, etc.)
- `@pytest.mark.requires_chrome`: Tests that need Chrome/ChromeDriver
- `@pytest.mark.requires_credentials`: Tests that need Blinkist credentials

## Test Fixtures

### Mock Book Data

Located in `fixtures/`, includes:

1. **test-book-minimal.json** - Minimal valid book for basic testing
2. **test-book-unicode.json** - Tests Unicode handling (German umlauts, emojis, CJK characters)
3. **test-book-long-title.json** - Tests path length limits (Windows MAX_PATH)
4. **test-book-malformed.json** - Tests error handling with missing/invalid data

### Shared Fixtures (conftest.py)

- `setup_templates`: Copies template files to tmp directory for isolated testing

## Coverage Goals

- **utils.py**: >95% coverage ✅ (currently 96%)
- **generator.py**: >80% coverage 🚧 (in progress)
- **scraper.py**: >60% coverage ⏸️ (requires mocking Selenium)

## Writing New Tests

### Example: Testing a utility function

```python
import pytest
from blinkistscraper.utils import sanitize_name

def test_sanitize_removes_forbidden_chars():
    """Test that forbidden characters are removed"""
    assert sanitize_name('Test: Book') == 'Test Book'
    assert sanitize_name('Test/Book') == 'TestBook'
```

### Example: Testing with fixtures

```python
@pytest.mark.unit
def test_epub_generation(minimal_book_json, setup_templates):
    """Test EPUB generation with minimal data"""
    from blinkistscraper.generator import generate_book_epub

    result = generate_book_epub(minimal_book_json)
    assert os.path.exists(result)
```

## Known Limitations

1. **No Selenium mocking yet**: Scraper tests are limited without mocking
2. **No Chrome in CI**: Integration tests requiring Chrome need to be skipped in CI
3. **No PDF testing**: wkhtmltopdf not always available

## Future Improvements

- [ ] Add Selenium WebDriver mocking for scraper.py tests
- [ ] Add CLI integration tests
- [ ] Add GitHub Actions CI workflow
- [ ] Add mutation testing (mutmut)
- [ ] Improve test isolation (avoid file system side effects)
