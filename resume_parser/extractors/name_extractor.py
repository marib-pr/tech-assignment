"""Name extractor using rule-based strategy."""

import re

from resume_parser.extractors.base import FieldExtractor


class NameExtractor(FieldExtractor):
    """Extracts candidate name using rule-based heuristics.
    
    Strategy: The name is typically the first meaningful line in a resume,
    consisting of 2-4 capitalized words without special characters.
    """
    
    # Pattern for a typical name: 2-4 words, each starting with capital letter
    NAME_PATTERN = r'^([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3})$'
    
    @property
    def field_name(self) -> str:
        return "name"
    
    def extract(self, text: str) -> str:
        """
        Extract the candidate's name from resume text.
        
        Args:
            text: Resume text content.
            
        Returns:
            The extracted name, or empty string if not found.
        """
        lines = text.strip().split('\n')
        
        for line in lines[:10]:  # Check first 10 lines
            line = line.strip()
            
            # Skip empty lines or lines with email/phone
            if not line or '@' in line or any(c.isdigit() for c in line):
                continue
            
            # Check if line matches name pattern
            match = re.match(self.NAME_PATTERN, line)
            if match:
                return match.group(1)
            
            # Fallback: first line with 2-4 words, mostly alphabetic
            words = line.split()
            if 2 <= len(words) <= 4:
                if all(word.replace('-', '').replace("'", '').isalpha() for word in words):
                    return line
        
        return ""



