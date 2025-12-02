"""Resume Parser Framework - Main orchestration class."""

from pathlib import Path
from typing import Dict, Optional

from resume_parser.parsers.base import FileParser
from resume_parser.parsers.pdf_parser import PDFParser
from resume_parser.parsers.word_parser import WordParser
from resume_parser.extractors.base import FieldExtractor
from resume_parser.extractors.name_extractor import NameExtractor
from resume_parser.extractors.email_extractor import EmailExtractor
from resume_parser.extractors.skills_extractor import SkillsExtractor
from resume_parser.resume_extractor import ResumeExtractor
from resume_parser.models.resume_data import ResumeData


class ResumeParserFramework:
    """Main framework class combining FileParser and ResumeExtractor.
    
    Provides a single method to parse resumes from various file formats
    and extract structured information.
    """
    
    def __init__(
        self,
        parsers: Optional[Dict[str, FileParser]] = None,
        extractors: Optional[Dict[str, FieldExtractor]] = None,
    ):
        """
        Initialize the framework.
        
        Args:
            parsers: Dictionary mapping file extensions to parser instances.
                    If None, default parsers for PDF and DOCX are used.
            extractors: Dictionary mapping field names to extractor instances.
                       If None, default extractors are used.
        """
        # Set up default parsers if not provided
        if parsers is None:
            parsers = {
                ".pdf": PDFParser(),
                ".docx": WordParser(),
            }
        self._parsers = parsers
        
        # Set up default extractors if not provided
        if extractors is None:
            extractors = {
                "name": NameExtractor(),
                "email": EmailExtractor(),
                "skills": SkillsExtractor(),
            }
        
        self._resume_extractor = ResumeExtractor(extractors)
    
    def _get_parser(self, file_path: str) -> FileParser:
        """Get the appropriate parser based on file extension."""
        ext = Path(file_path).suffix.lower()
        
        if ext not in self._parsers:
            supported = list(self._parsers.keys())
            raise ValueError(
                f"Unsupported file format: {ext}. Supported formats: {supported}"
            )
        
        return self._parsers[ext]
    
    def parse_resume(self, file_path: str) -> ResumeData:
        """
        Parse a resume file and extract structured information.
        
        Args:
            file_path: Path to the resume file (.pdf or .docx).
            
        Returns:
            ResumeData instance containing name, email, and skills.
            
        Raises:
            FileNotFoundError: If the file does not exist.
            ValueError: If the file format is not supported.
        """
        # Validate file exists
        if not Path(file_path).exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Get appropriate parser and extract text
        parser = self._get_parser(file_path)
        text = parser.parse(file_path)
        
        # Extract fields from text
        return self._resume_extractor.extract(text)



