"""Abstract base class for file parsers."""

from abc import ABC, abstractmethod


class FileParser(ABC):
    """Abstract base class defining the interface for file parsers."""
    
    @abstractmethod
    def parse(self, file_path: str) -> str:
        """
        Parse a file and extract its text content.
        
        Args:
            file_path: Path to the file to parse.
            
        Returns:
            Extracted text content from the file.
            
        Raises:
            FileNotFoundError: If the file does not exist.
            ValueError: If the file format is not supported.
        """
        pass
    
    @property
    @abstractmethod
    def supported_extensions(self) -> list[str]:
        """Return list of supported file extensions."""
        pass



