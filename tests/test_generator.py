"""
Unit tests for blinkistscraper.generator module
"""
import os
import json
import pytest
from blinkistscraper.generator import generate_book_epub, generate_book_html


@pytest.fixture
def minimal_book_json():
    """Minimal valid book JSON for testing"""
    return {
        "id": "test-001",
        "slug": "test-book",
        "title": "Test Book",
        "author": "Test Author",
        "language": "en",
        "category": "Testing",
        "synopsis": "A test book",
        "about_the_book": "This is a test book.",
        "image": "",
        "image_url": "",
        "chapters": [
            {
                "order_no": 0,
                "title": "Chapter 1",
                "content": "<p>Chapter 1 content</p>"
            }
        ]
    }


@pytest.fixture
def book_with_missing_fields():
    """Book JSON with some missing optional fields"""
    return {
        "slug": "test-book-minimal",
        "title": "Test Book Minimal",
        "author": "Test Author",
        "chapters": [
            {
                "order_no": 0,
                "title": "Chapter 1",
                "content": "<p>Content</p>"
            }
        ]
    }


@pytest.fixture
def book_with_unicode():
    """Book JSON with Unicode characters"""
    return {
        "id": "test-unicode",
        "slug": "test-unicode",
        "title": "Test Book with Üñíçödé 日本語",
        "author": "Tëst Ãûthör",
        "language": "de",
        "category": "Testing",
        "synopsis": "Unicode test 🚀",
        "about_the_book": "This book tests Unicode handling.",
        "chapters": [
            {
                "order_no": 0,
                "title": "Kapitel 1",
                "content": "<p>Inhalt mit Umlauten: äöüß</p>"
            }
        ]
    }


@pytest.fixture
def book_with_malformed_chapters():
    """Book JSON with malformed chapters"""
    return {
        "id": "test-malformed",
        "slug": "test-malformed",
        "title": "Test Book Malformed",
        "author": "Test Author",
        "category": "Testing",
        "synopsis": "Test malformed data",
        "chapters": [
            {
                "order_no": 0,
                "title": "Good Chapter",
                "content": "<p>This is fine</p>"
            },
            {
                "order_no": 1,
                "title": "Chapter Without Content"
                # Missing content key
            },
            {
                "order_no": 2,
                "content": "<p>Content without title</p>"
                # Missing title key
            },
            {
                "order_no": 3
                # Missing both title and content
            }
        ]
    }


class TestGenerateBookEpub:
    """Tests for generate_book_epub function"""

    @pytest.mark.unit
    def test_epub_generation_minimal(self, minimal_book_json, setup_templates):
        """Test EPUB generation with minimal valid data"""
        os.makedirs("books/Testing/Test Author - Test Book", exist_ok=True)

        # Generate EPUB
        result = generate_book_epub(minimal_book_json)

        # Check that file was created
        assert os.path.exists(result)
        assert result.endswith('.epub')

    @pytest.mark.unit
    def test_epub_with_missing_fields(self, book_with_missing_fields, setup_templates):
        """Test that EPUB generation handles missing optional fields gracefully"""
        os.makedirs("books/Uncategorized/Test Author - Test Book Minimal", exist_ok=True)

        # Should not raise exception
        result = generate_book_epub(book_with_missing_fields)
        assert os.path.exists(result)

    @pytest.mark.unit
    def test_epub_with_unicode(self, book_with_unicode, tmp_path, monkeypatch):
        """Test EPUB generation with Unicode characters"""
        monkeypatch.chdir(tmp_path)
        # Create directory with Unicode characters
        unicode_dir = "books/Testing/Tëst Ãûthör - Test Book with Üñíçödé 日本語"
        os.makedirs(unicode_dir, exist_ok=True)

        result = generate_book_epub(book_with_unicode)
        assert os.path.exists(result)

    @pytest.mark.unit
    def test_epub_with_malformed_chapters(self, book_with_malformed_chapters, tmp_path, monkeypatch):
        """Test that malformed chapters are handled gracefully"""
        monkeypatch.chdir(tmp_path)
        os.makedirs("books/Testing/Test Author - Test Book Malformed", exist_ok=True)

        # Should not crash, but should skip invalid chapters
        result = generate_book_epub(book_with_malformed_chapters)
        assert os.path.exists(result)

    @pytest.mark.unit
    def test_epub_skip_existing(self, minimal_book_json, tmp_path, monkeypatch):
        """Test that existing EPUB is not regenerated"""
        monkeypatch.chdir(tmp_path)
        book_dir = "books/Testing/Test Author - Test Book"
        os.makedirs(book_dir, exist_ok=True)

        # First generation
        result1 = generate_book_epub(minimal_book_json)
        mtime1 = os.path.getmtime(result1)

        # Second generation (should skip)
        import time
        time.sleep(0.1)  # Ensure time difference
        result2 = generate_book_epub(minimal_book_json)
        mtime2 = os.path.getmtime(result2)

        # File should not have been modified
        assert mtime1 == mtime2


class TestGenerateBookHtml:
    """Tests for generate_book_html function"""

    @pytest.mark.unit
    def test_html_generation_minimal(self, minimal_book_json, tmp_path, monkeypatch):
        """Test HTML generation with minimal valid data"""
        monkeypatch.chdir(tmp_path)

        # Create templates directory with minimal templates
        os.makedirs("templates", exist_ok=True)
        with open("templates/book.html", "w") as f:
            f.write("<html><body><h1>{title}</h1><p>{author}</p>{__chapters__}</body></html>")
        with open("templates/chapter.html", "w") as f:
            f.write("<div><h2>{title}</h2>{content}</div>")

        os.makedirs("books/Testing/Test Author - Test Book", exist_ok=True)

        # Generate HTML
        result = generate_book_html(minimal_book_json)

        # Check that file was created
        assert os.path.exists(result)
        assert result.endswith('.html')

        # Check content
        with open(result, 'r') as f:
            content = f.read()
            assert 'Test Book' in content
            assert 'Test Author' in content

    @pytest.mark.unit
    def test_html_skip_existing(self, minimal_book_json, tmp_path, monkeypatch):
        """Test that existing HTML is not regenerated"""
        monkeypatch.chdir(tmp_path)

        # Create templates
        os.makedirs("templates", exist_ok=True)
        with open("templates/book.html", "w") as f:
            f.write("<html><body>{title}</body></html>")
        with open("templates/chapter.html", "w") as f:
            f.write("<div>{title}</div>")

        book_dir = "books/Testing/Test Author - Test Book"
        os.makedirs(book_dir, exist_ok=True)

        # First generation
        result1 = generate_book_html(minimal_book_json)
        mtime1 = os.path.getmtime(result1)

        # Second generation (should skip)
        import time
        time.sleep(0.1)
        result2 = generate_book_html(minimal_book_json)
        mtime2 = os.path.getmtime(result2)

        # File should not have been modified
        assert mtime1 == mtime2
