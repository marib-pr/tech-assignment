"""Email extractor using regex-based strategy."""

import re

from resume_parser.extractors.base import FieldExtractor


class EmailExtractor(FieldExtractor):
    """Extracts email addresses using regex pattern matching."""
    
    # Standard email regex pattern
    EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    @property
    def field_name(self) -> str:
        return "email"
    
    def extract(self, text: str) -> str:
        """
        Extract the first email address found in the text.
        
        Args:
            text: Resume text content.
            
        Returns:
            The first email address found, or empty string if none.
        """
        match = re.search(self.EMAIL_PATTERN, text)
        return match.group(0) if match else ""



