"""Resume Extractor coordinator class."""

from typing import Dict

from resume_parser.extractors.base import FieldExtractor
from resume_parser.models.resume_data import ResumeData


class ResumeExtractor:
    """Coordinates extraction of all fields from resume text.
    
    Takes a dictionary of field extractors and orchestrates extraction
    for all fields to produce a ResumeData instance.
    """
    
    def __init__(self, extractors: Dict[str, FieldExtractor]):
        """
        Initialize the resume extractor.
        
        Args:
            extractors: Dictionary mapping field names to extractor instances.
                       Expected keys: "name", "email", "skills"
        """
        self._extractors = extractors
        self._validate_extractors()
    
    def _validate_extractors(self):
        """Validate that required extractors are provided."""
        required_fields = {"name", "email", "skills"}
        provided_fields = set(self._extractors.keys())
        
        missing = required_fields - provided_fields
        if missing:
            raise ValueError(f"Missing required extractors: {missing}")
    
    def extract(self, text: str) -> ResumeData:
        """
        Extract all fields from resume text.
        
        Args:
            text: Raw text content from a resume.
            
        Returns:
            ResumeData instance with extracted fields.
        """
        name = self._extractors["name"].extract(text)
        email = self._extractors["email"].extract(text)
        skills = self._extractors["skills"].extract(text)
        
        return ResumeData(name=name, email=email, skills=skills)



