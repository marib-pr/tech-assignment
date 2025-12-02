"""Tests for the ResumeExtractor coordinator."""

import pytest
from unittest.mock import Mock

from resume_parser.resume_extractor import ResumeExtractor
from resume_parser.extractors.base import FieldExtractor
from resume_parser.models.resume_data import ResumeData


class MockExtractor(FieldExtractor):
    """Mock extractor for testing."""
    
    def __init__(self, field_name: str, return_value):
        self._field_name = field_name
        self._return_value = return_value
    
    @property
    def field_name(self) -> str:
        return self._field_name
    
    def extract(self, text: str):
        return self._return_value


class TestResumeExtractor:
    """Test suite for ResumeExtractor coordinator."""
    
    @pytest.fixture
    def extractors(self):
        """Create mock extractors for testing."""
        return {
            "name": MockExtractor("name", "John Doe"),
            "email": MockExtractor("email", "john@example.com"),
            "skills": MockExtractor("skills", ["Python", "Java"]),
        }
    
    @pytest.fixture
    def coordinator(self, extractors):
        """Create ResumeExtractor instance."""
        return ResumeExtractor(extractors)
    
    def test_initialization(self, coordinator):
        """Test successful initialization."""
        assert coordinator is not None
    
    def test_initialization_missing_extractor(self):
        """Test that initialization fails with missing extractors."""
        incomplete_extractors = {
            "name": MockExtractor("name", "John"),
            # Missing email and skills
        }
        
        with pytest.raises(ValueError, match="Missing required extractors"):
            ResumeExtractor(incomplete_extractors)
    
    def test_extract(self, coordinator):
        """Test extraction of all fields."""
        text = "Sample resume text"
        
        result = coordinator.extract(text)
        
        assert isinstance(result, ResumeData)
        assert result.name == "John Doe"
        assert result.email == "john@example.com"
        assert result.skills == ["Python", "Java"]
