"""Word document parser implementation."""

from docx import Document

from resume_parser.parsers.base import FileParser


class WordParser(FileParser):
    """Parser for Word documents (.docx)."""
    
    @property
    def supported_extensions(self) -> list[str]:
        return [".docx"]
    
    def parse(self, file_path: str) -> str:
        """
        Parse a Word document and extract text content.
        
        Args:
            file_path: Path to the Word document.
            
        Returns:
            Extracted text from all paragraphs.
        """
        doc = Document(file_path)
        text_parts = []
        
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text_parts.append(paragraph.text)
        
        return "\n".join(text_parts)



