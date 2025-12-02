"""Unit tests for ResumeExtractor coordinator."""

import pytest
from resume_parser.resume_extractor import ResumeExtractor
from resume_parser.extractors.name_extractor import NameExtractor
from resume_parser.extractors.email_extractor import EmailExtractor
from resume_parser.extractors.skills_extractor import SkillsExtractor
from resume_parser.models.resume_data import ResumeData


class TestResumeExtractor:
    """Tests for ResumeExtractor."""
    
    def setup_method(self):
        self.extractors = {
            "name": NameExtractor(),
            "email": EmailExtractor(),
            "skills": SkillsExtractor(use_llm=False),
        }
        self.resume_extractor = ResumeExtractor(self.extractors)
    
    def test_extract_returns_resume_data(self):
        text = "John Doe\njohn@email.com\nSkills: Python, AWS"
        result = self.resume_extractor.extract(text)
        assert isinstance(result, ResumeData)
    
    def test_extract_all_fields(self):
        text = """
        Jane Smith
        jane.smith@company.com
        
        Skills: Python, JavaScript, Docker
        """
        result = self.resume_extractor.extract(text)
        assert result.name == "Jane Smith"
        assert result.email == "jane.smith@company.com"
        assert "Python" in result.skills
    
    def test_missing_extractor_raises_error(self):
        incomplete_extractors = {
            "name": NameExtractor(),
            "email": EmailExtractor(),
            # Missing "skills" extractor
        }
        with pytest.raises(ValueError, match="Missing required extractors"):
            ResumeExtractor(incomplete_extractors)


class TestResumeData:
    """Tests for ResumeData dataclass."""
    
    def test_creation(self):
        data = ResumeData(
            name="John Doe",
            email="john@email.com",
            skills=["Python", "AWS"]
        )
        assert data.name == "John Doe"
        assert data.email == "john@email.com"
        assert data.skills == ["Python", "AWS"]
    
    def test_to_dict(self):
        data = ResumeData(
            name="Jane",
            email="jane@test.com",
            skills=["Java"]
        )
        result = data.to_dict()
        assert result == {
            "name": "Jane",
            "email": "jane@test.com",
            "skills": ["Java"]
        }
    
    def test_to_json(self):
        data = ResumeData(
            name="Test",
            email="test@test.com",
            skills=["Python"]
        )
        json_str = data.to_json()
        assert '"name": "Test"' in json_str
        assert '"email": "test@test.com"' in json_str



