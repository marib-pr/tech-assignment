"""Unit tests for ResumeParserFramework."""

import pytest
from unittest.mock import Mock, patch
from resume_parser.framework import ResumeParserFramework
from resume_parser.parsers.base import FileParser
from resume_parser.extractors.base import FieldExtractor
from resume_parser.models.resume_data import ResumeData


class MockParser(FileParser):
    """Mock parser for testing."""
    
    def __init__(self, text: str = "Mock text"):
        self.text = text
    
    @property
    def supported_extensions(self) -> list[str]:
        return [".mock"]
    
    def parse(self, file_path: str) -> str:
        return self.text


class MockExtractor(FieldExtractor):
    """Mock extractor for testing."""
    
    def __init__(self, field: str, value):
        self._field = field
        self._value = value
    
    @property
    def field_name(self) -> str:
        return self._field
    
    def extract(self, text: str):
        return self._value


class TestResumeParserFramework:
    """Tests for ResumeParserFramework."""
    
    def test_init_with_defaults(self):
        framework = ResumeParserFramework()
        assert ".pdf" in framework._parsers
        assert ".docx" in framework._parsers
    
    def test_init_with_custom_parsers(self):
        mock_extractors = {
            "name": MockExtractor("name", "Test"),
            "email": MockExtractor("email", "test@test.com"),
            "skills": MockExtractor("skills", []),
        }
        custom_parsers = {".mock": MockParser()}
        framework = ResumeParserFramework(parsers=custom_parsers, extractors=mock_extractors)
        assert ".mock" in framework._parsers
        assert ".pdf" not in framework._parsers
    
    def test_unsupported_format_raises_error(self):
        framework = ResumeParserFramework()
        with pytest.raises(ValueError, match="Unsupported file format"):
            framework._get_parser("resume.txt")
    
    def test_file_not_found_raises_error(self):
        framework = ResumeParserFramework()
        with pytest.raises(FileNotFoundError):
            framework.parse_resume("nonexistent_file.pdf")
    
    @patch('pathlib.Path.exists', return_value=True)
    def test_parse_resume_integration(self, mock_exists):
        """Test framework with mock components."""
        mock_parser = MockParser(
            "John Doe\njohn@email.com\nSkills: Python, AWS"
        )
        mock_extractors = {
            "name": MockExtractor("name", "John Doe"),
            "email": MockExtractor("email", "john@email.com"),
            "skills": MockExtractor("skills", ["Python", "AWS"]),
        }
        
        framework = ResumeParserFramework(
            parsers={".mock": mock_parser},
            extractors=mock_extractors
        )
        
        result = framework.parse_resume("test.mock")
        
        assert isinstance(result, ResumeData)
        assert result.name == "John Doe"
        assert result.email == "john@email.com"
        assert result.skills == ["Python", "AWS"]


class TestParserSelection:
    """Tests for parser selection based on file extension."""
    
    def test_pdf_extension(self):
        framework = ResumeParserFramework()
        parser = framework._get_parser("resume.pdf")
        assert ".pdf" in parser.supported_extensions
    
    def test_docx_extension(self):
        framework = ResumeParserFramework()
        parser = framework._get_parser("resume.docx")
        assert ".docx" in parser.supported_extensions
    
    def test_case_insensitive_extension(self):
        framework = ResumeParserFramework()
        parser = framework._get_parser("resume.PDF")
        assert ".pdf" in parser.supported_extensions
