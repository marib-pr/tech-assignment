"""Tests for the ResumeData model."""

import pytest
import json

from resume_parser.models.resume_data import ResumeData


class TestResumeData:
    """Test suite for ResumeData dataclass."""
    
    def test_initialization_with_values(self):
        """Test initialization with provided values."""
        resume = ResumeData(
            name="John Doe",
            email="john.doe@example.com",
            skills=["Python", "Machine Learning"]
        )
        
        assert resume.name == "John Doe"
        assert resume.email == "john.doe@example.com"
        assert resume.skills == ["Python", "Machine Learning"]
    
    def test_to_dict(self):
        """Test conversion to dictionary."""
        resume = ResumeData(
            name="Jane Smith",
            email="jane@example.com",
            skills=["JavaScript", "React"]
        )
        
        result = resume.to_dict()
        
        assert isinstance(result, dict)
        assert result["name"] == "Jane Smith"
        assert result["email"] == "jane@example.com"
        assert result["skills"] == ["JavaScript", "React"]
    
    def test_to_json(self):
        """Test conversion to JSON string."""
        resume = ResumeData(
            name="Test User",
            email="test@example.com",
            skills=["Python"]
        )
        
        json_str = resume.to_json()
        
        # Verify it's valid JSON
        parsed = json.loads(json_str)
        assert parsed["name"] == "Test User"
        assert parsed["email"] == "test@example.com"
        assert parsed["skills"] == ["Python"]
    
    def test_equality(self):
        """Test that two ResumeData with same values are equal."""
        resume1 = ResumeData(
            name="Test",
            email="test@test.com",
            skills=["Python"]
        )
        resume2 = ResumeData(
            name="Test",
            email="test@test.com",
            skills=["Python"]
        )
        
        assert resume1 == resume2
