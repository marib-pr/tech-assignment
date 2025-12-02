"""PDF file parser implementation."""

from pypdf import PdfReader

from resume_parser.parsers.base import FileParser


class PDFParser(FileParser):
    """Parser for PDF files."""
    
    @property
    def supported_extensions(self) -> list[str]:
        return [".pdf"]
    
    def parse(self, file_path: str) -> str:
        """
        Parse a PDF file and extract text content.
        
        Args:
            file_path: Path to the PDF file.
            
        Returns:
            Extracted text from all pages.
        """
        reader = PdfReader(file_path)
        text_parts = []
        
        for page in reader.pages:
            text = page.extract_text()
            if text:
                text_parts.append(text)
        
        return "\n".join(text_parts)



