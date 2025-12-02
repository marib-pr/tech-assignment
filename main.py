"""
Usage Examples for Resume Parser Framework

This script demonstrates how to use the framework to parse resumes
from both Word documents (.docx) and PDF files (.pdf).

Run from project root:
    python main.py
"""

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

from resume_parser.framework import ResumeParserFramework
from resume_parser.resume_extractor import ResumeExtractor
from resume_parser.extractors.name_extractor import NameExtractor
from resume_parser.extractors.email_extractor import EmailExtractor
from resume_parser.extractors.skills_extractor import SkillsExtractor


def example_1_parse_word_resume():
    """
    Example 1: Parse a Word resume using field-specific extractors.
    """
    print("=" * 60)
    print("Example 1: Parse Word Resume with Custom Extractors")
    print("=" * 60)
    
    # Check if API key is available
    has_api_key = bool(os.environ.get("GEMINI_API_KEY"))
    
    # Configure field-specific extractors
    extractors = {
        "name": NameExtractor(),           # Rule-based extraction
        "email": EmailExtractor(),         # Regex-based extraction
        "skills": SkillsExtractor(use_llm=has_api_key),  # LLM if key available
    }
    
    # Create framework with custom extractors
    framework = ResumeParserFramework(extractors=extractors)
    
    print(f"LLM-based extraction: {'Enabled' if has_api_key else 'Disabled (no API key)'}")
    print(f"Supported formats: {list(framework._parsers.keys())}")
    print("Usage: framework.parse_resume('path/to/resume.docx')")
    print()


def example_2_parse_pdf_resume():
    """
    Example 2: Parse a PDF resume using field-specific extractors.
    """
    print("=" * 60)
    print("Example 2: Parse PDF Resume with Default Extractors")
    print("=" * 60)
    
    # Create framework with default configuration
    framework = ResumeParserFramework()
    
    print(f"Supported formats: {list(framework._parsers.keys())}")
    print("Usage: framework.parse_resume('path/to/resume.pdf')")
    print()


def example_3_demo_with_sample_text():
    """
    Example 3: Demo extraction with sample text (no file needed).
    """
    print("=" * 60)
    print("Example 3: Demo with Sample Resume Text")
    print("=" * 60)
    
    # Sample resume text
    sample_text = """
    Jane Doe
    Software Engineer
    
    Contact: jane.doe@gmail.com | (555) 123-4567
    
    Summary:
    Experienced software engineer with 5+ years in backend development.
    
    Technical Skills:
    - Python, JavaScript, TypeScript
    - Django, Flask, React
    - AWS, Docker, Kubernetes
    - Machine Learning, TensorFlow
    
    Experience:
    Senior Software Engineer at TechCorp (2020-Present)
    - Developed microservices architecture
    - Implemented CI/CD pipelines
    """
    
    # Check if API key is available
    has_api_key = bool(os.environ.get("GEMINI_API_KEY"))
    
    # Create extractors - use LLM if API key is available
    extractors = {
        "name": NameExtractor(),
        "email": EmailExtractor(),
        "skills": SkillsExtractor(use_llm=has_api_key),
    }
    
    print(f"Using: {'LLM (Gemini)' if has_api_key else 'Keyword-based'} extraction")
    print()
    
    # Create resume extractor coordinator
    resume_extractor = ResumeExtractor(extractors)
    
    # Extract fields
    result = resume_extractor.extract(sample_text)
    
    print("Extracted Resume Data:")
    print(result.to_json())
    print()


if __name__ == "__main__":
    print("\n" + "#" * 60)
    print("#  Resume Parser Framework - Usage Examples")
    print("#" * 60 + "\n")
    
    example_1_parse_word_resume()
    example_2_parse_pdf_resume()
    example_3_demo_with_sample_text()
    
    print("=" * 60)
    if os.environ.get("GEMINI_API_KEY"):
        print("✓ GEMINI_API_KEY detected - LLM extraction enabled!")
    else:
        print("To enable LLM extraction:")
        print("1. Add GEMINI_API_KEY to .env file")
        print("2. Get free key at: https://aistudio.google.com/")
    print("=" * 60)
