"""Abstract base class for field extractors."""

from abc import ABC, abstractmethod
from typing import Any


class FieldExtractor(ABC):
    """Abstract base class defining the interface for field extractors."""
    
    @abstractmethod
    def extract(self, text: str) -> Any:
        """
        Extract a specific field from the resume text.
        
        Args:
            text: The raw text content from a resume.
            
        Returns:
            The extracted field value.
        """
        pass
    
    @property
    @abstractmethod
    def field_name(self) -> str:
        """Return the name of the field this extractor handles."""
        pass



