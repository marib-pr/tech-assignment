"""Tests for file parsers."""

import pytest
from pathlib import Path
from unittest.mock import Mock, patch
import tempfile
import os

from resume_parser.parsers.base import FileParser
from resume_parser.parsers.pdf_parser import PDFParser
from resume_parser.parsers.word_parser import WordParser


class TestFileParserBase:
    """Test suite for FileParser abstract base class."""
    
    def test_abstract_methods(self):
        """Test that FileParser cannot be instantiated directly."""
        with pytest.raises(TypeError):
            FileParser()


class TestPDFParser:
    """Test suite for PDFParser."""
    
    @pytest.fixture
    def parser(self):
        return PDFParser()
    
    def test_supported_extensions(self, parser):
        """Test that .pdf extension is supported."""
        assert ".pdf" in parser.supported_extensions
    
    def test_parse_nonexistent_file(self, parser):
        """Test parsing a non-existent file raises error."""
        with pytest.raises(Exception):
            parser.parse("/nonexistent/resume.pdf")
    
    @patch("resume_parser.parsers.pdf_parser.PdfReader")
    def test_parse_pdf_success(self, mock_reader_class, parser):
        """Test successful PDF parsing."""
        # Create mock page
        mock_page = Mock()
        mock_page.extract_text.return_value = "Test content from PDF"
        
        # Create mock reader
        mock_reader = Mock()
        mock_reader.pages = [mock_page]
        mock_reader_class.return_value = mock_reader
        
        # Create a temporary PDF file
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            f.write(b"%PDF-1.4 test")
            temp_path = f.name
        
        try:
            result = parser.parse(temp_path)
            assert "Test content from PDF" in result
        finally:
            os.unlink(temp_path)


class TestWordParser:
    """Test suite for WordParser."""
    
    @pytest.fixture
    def parser(self):
        return WordParser()
    
    def test_supported_extensions(self, parser):
        """Test that .docx extension is supported."""
        assert ".docx" in parser.supported_extensions
    
    def test_parse_nonexistent_file(self, parser):
        """Test parsing a non-existent file raises error."""
        with pytest.raises(Exception):
            parser.parse("/nonexistent/resume.docx")
    
    @patch("resume_parser.parsers.word_parser.Document")
    def test_parse_word_success(self, mock_document_class, parser):
        """Test successful Word document parsing."""
        # Create mock paragraphs
        mock_para1 = Mock()
        mock_para1.text = "John Doe"
        mock_para2 = Mock()
        mock_para2.text = "Software Developer"
        
        # Create mock document
        mock_doc = Mock()
        mock_doc.paragraphs = [mock_para1, mock_para2]
        mock_document_class.return_value = mock_doc
        
        # Create a temporary .docx file
        with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as f:
            f.write(b"PK")  # ZIP header for docx
            temp_path = f.name
        
        try:
            result = parser.parse(temp_path)
            
            assert "John Doe" in result
            assert "Software Developer" in result
        finally:
            os.unlink(temp_path)
