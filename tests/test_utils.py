"""
Unit tests for blinkistscraper.utils module
"""
import os
import json
import pytest
from blinkistscraper.utils import (
    sanitize_name,
    get_book_pretty_filename,
    get_book_pretty_filepath,
    get_book_dump_filename,
    get_or_read_json,
    is_installed
)


class TestSanitizeName:
    """Tests for sanitize_name function"""

    def test_basic_sanitization(self):
        """Test removal of forbidden characters"""
        assert sanitize_name('Test: Book') == 'Test Book'
        assert sanitize_name('Test|Book') == 'TestBook'
        assert sanitize_name('Test/Book') == 'TestBook'
        assert sanitize_name('Test\\Book') == 'TestBook'
        assert sanitize_name('Test*Book') == 'TestBook'
        assert sanitize_name('Test?Book') == 'TestBook'
        assert sanitize_name('Test"Book') == 'TestBook'
        assert sanitize_name('Test<Book>') == 'TestBook'

    def test_dots_removed(self):
        """Test that dots are removed"""
        assert sanitize_name('Test. Book.') == 'Test Book'
        assert sanitize_name('Dr. Test') == 'Dr Test'

    def test_whitespace_trimmed(self):
        """Test that leading/trailing whitespace is trimmed"""
        assert sanitize_name('  Test Book  ') == 'Test Book'
        assert sanitize_name('\tTest Book\n') == 'Test Book'

    def test_unicode_preserved(self):
        """Test that Unicode characters are preserved"""
        assert sanitize_name('Tëst Ãûthör') == 'Tëst Ãûthör'
        assert sanitize_name('日本語') == '日本語'
        assert sanitize_name('Привет мир') == 'Привет мир'

    def test_emojis_preserved(self):
        """Test that emojis are preserved"""
        result = sanitize_name('Test 🚀 Book 🎉')
        assert '🚀' in result
        assert '🎉' in result

    def test_empty_string(self):
        """Test empty string handling"""
        assert sanitize_name('') == ''
        assert sanitize_name('   ') == ''

    def test_multiple_forbidden_chars(self):
        """Test string with multiple forbidden characters"""
        assert sanitize_name('A*B|C/D\\E:F"G<H>I?J.') == 'ABCDEFGHIJ'


class TestGetBookPrettyFilename:
    """Tests for get_book_pretty_filename function"""

    def test_basic_filename(self):
        """Test basic filename generation"""
        book_json = {
            'author': 'Test Author',
            'title': 'Test Book'
        }
        assert get_book_pretty_filename(book_json) == 'Test Author - Test Book'

    def test_filename_with_extension(self):
        """Test filename with extension"""
        book_json = {
            'author': 'Test Author',
            'title': 'Test Book'
        }
        assert get_book_pretty_filename(book_json, '.html') == 'Test Author - Test Book.html'
        assert get_book_pretty_filename(book_json, '.epub') == 'Test Author - Test Book.epub'

    def test_filename_sanitization(self):
        """Test that forbidden characters are sanitized"""
        book_json = {
            'author': 'Test: Author',
            'title': 'Test/Book'
        }
        result = get_book_pretty_filename(book_json)
        assert ':' not in result
        assert '/' not in result
        assert result == 'Test Author - TestBook'

    def test_unicode_filename(self):
        """Test Unicode in filenames"""
        book_json = {
            'author': 'Tëst Ãûthör',
            'title': 'Test Book with Üñíçödé 日本語'
        }
        result = get_book_pretty_filename(book_json)
        assert 'Tëst Ãûthör' in result
        assert '日本語' in result


class TestGetBookPrettyFilepath:
    """Tests for get_book_pretty_filepath function"""

    def test_basic_filepath(self):
        """Test basic filepath generation"""
        book_json = {
            'author': 'Test Author',
            'title': 'Test Book',
            'category': 'Testing'
        }
        result = get_book_pretty_filepath(book_json)
        assert 'books' in result
        assert 'Testing' in result
        assert 'Test Author - Test Book' in result

    def test_long_path_windows_format(self):
        """Test that very long paths get Windows UNC prefix"""
        book_json = {
            'author': 'Author Name That Is Also Quite Long To Test Edge Cases',
            'title': 'Test Book with an Extremely Long Title That Might Cause Filesystem Issues on Some Operating Systems Especially Windows with 260 Character Path Limits',
            'category': 'Testing & Quality Assurance'
        }
        result = get_book_pretty_filepath(book_json)
        # Path should be >= 260 characters, so it should get UNC prefix
        if len(result) >= 260:
            assert result.startswith('\\\\?\\')


class TestGetBookDumpFilename:
    """Tests for get_book_dump_filename function"""

    def test_dump_from_url(self):
        """Test dump filename from URL"""
        url = 'https://www.blinkist.com/en/books/test-book'
        result = get_book_dump_filename(url)
        assert result == os.path.join('dump', 'test-book.json')

    def test_dump_from_json(self):
        """Test dump filename from JSON object"""
        book_json = {'slug': 'test-book-slug'}
        result = get_book_dump_filename(book_json)
        assert result == os.path.join('dump', 'test-book-slug.json')


class TestGetOrReadJson:
    """Tests for get_or_read_json function"""

    def test_dict_passthrough(self):
        """Test that dict is returned as-is"""
        book_json = {'title': 'Test Book', 'author': 'Test Author'}
        result = get_or_read_json(book_json)
        assert result == book_json
        assert result is book_json  # Same object

    def test_file_reading(self, tmp_path):
        """Test reading JSON from file"""
        # Create temporary JSON file
        test_data = {'title': 'Test Book', 'author': 'Test Author'}
        json_file = tmp_path / "test.json"
        json_file.write_text(json.dumps(test_data))

        # Read it back
        result = get_or_read_json(str(json_file))
        assert result == test_data

    def test_file_not_found(self):
        """Test that FileNotFoundError is raised for missing file"""
        with pytest.raises(FileNotFoundError):
            get_or_read_json('/nonexistent/file.json')


class TestIsInstalled:
    """Tests for is_installed function"""

    def test_installed_tool(self):
        """Test detection of installed tool (python should exist)"""
        # python3 should be available in test environment
        result = is_installed('python3')
        assert result is not None

    def test_nonexistent_tool(self):
        """Test detection of non-existent tool"""
        result = is_installed('this-tool-definitely-does-not-exist-12345')
        assert result is None
