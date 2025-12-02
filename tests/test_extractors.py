"""Unit tests for field extractors."""

import pytest
from resume_parser.extractors.email_extractor import EmailExtractor
from resume_parser.extractors.name_extractor import NameExtractor
from resume_parser.extractors.skills_extractor import SkillsExtractor


class TestEmailExtractor:
    """Tests for EmailExtractor."""
    
    def setup_method(self):
        self.extractor = EmailExtractor()
    
    def test_field_name(self):
        assert self.extractor.field_name == "email"
    
    def test_extract_valid_email(self):
        text = "Contact me at john.doe@example.com for more info."
        assert self.extractor.extract(text) == "john.doe@example.com"
    
    def test_extract_email_with_numbers(self):
        text = "Email: jane123@company.org"
        assert self.extractor.extract(text) == "jane123@company.org"
    
    def test_extract_first_email_when_multiple(self):
        text = "Primary: first@email.com, Secondary: second@email.com"
        assert self.extractor.extract(text) == "first@email.com"
    
    def test_extract_no_email(self):
        text = "No email address here"
        assert self.extractor.extract(text) == ""
    
    def test_extract_email_from_resume_text(self):
        text = """
        John Doe
        Software Engineer
        Phone: 555-1234
        Email: john.doe@gmail.com
        """
        assert self.extractor.extract(text) == "john.doe@gmail.com"


class TestNameExtractor:
    """Tests for NameExtractor."""
    
    def setup_method(self):
        self.extractor = NameExtractor()
    
    def test_field_name(self):
        assert self.extractor.field_name == "name"
    
    def test_extract_simple_name(self):
        text = "John Doe\njohn@email.com\nSoftware Engineer"
        assert self.extractor.extract(text) == "John Doe"
    
    def test_extract_name_with_middle(self):
        text = "John Michael Doe\nExperience:"
        assert self.extractor.extract(text) == "John Michael Doe"
    
    def test_extract_name_skips_email_line(self):
        text = "john@email.com\nJane Smith\nDeveloper"
        assert self.extractor.extract(text) == "Jane Smith"
    
    def test_extract_name_skips_phone(self):
        text = "555-123-4567\nAlice Johnson\nEngineer"
        assert self.extractor.extract(text) == "Alice Johnson"
    
    def test_extract_no_name(self):
        text = "123 Main St\njohn@email.com\n555-1234"
        assert self.extractor.extract(text) == ""


class TestSkillsExtractor:
    """Tests for SkillsExtractor (keyword-based fallback)."""
    
    def setup_method(self):
        # Use keyword-based extraction for testing (no LLM)
        self.extractor = SkillsExtractor(use_llm=False)
    
    def test_field_name(self):
        assert self.extractor.field_name == "skills"
    
    def test_extract_single_skill(self):
        text = "Proficient in Python programming"
        skills = self.extractor.extract(text)
        assert "Python" in skills
    
    def test_extract_multiple_skills(self):
        text = """
        Skills:
        - Python
        - JavaScript
        - Docker
        - AWS
        """
        skills = self.extractor.extract(text)
        assert "Python" in skills
        assert "JavaScript" in skills
        assert "Docker" in skills
        assert "AWS" in skills
    
    def test_extract_case_insensitive(self):
        text = "Experience with PYTHON and machine learning"
        skills = self.extractor.extract(text)
        assert "Python" in skills
        assert "Machine Learning" in skills
    
    def test_extract_no_skills(self):
        text = "No relevant technical skills mentioned"
        skills = self.extractor.extract(text)
        # May find some skills depending on text, but should return a list
        assert isinstance(skills, list)
    
    def test_extract_from_resume_text(self):
        text = """
        Jane Doe
        Senior Software Engineer
        
        Technical Skills:
        Python, JavaScript, React, AWS, Docker, Kubernetes
        Machine Learning, TensorFlow, PyTorch
        """
        skills = self.extractor.extract(text)
        assert len(skills) >= 5
        assert "Python" in skills
        assert "React" in skills
