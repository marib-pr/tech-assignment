"""
Example Usage of the Resume Parsing Framework

This script demonstrates how to:
1. Parse a Word resume using field-specific extractors
2. Parse a PDF resume using field-specific extractors
3. Use LLM-based extraction for skills

Run this script from the project root:
    python -m examples.example_usage
"""

import os

from resume_parser import (
    ResumeParserFramework,
    ResumeExtractor,
    NameExtractor,
    EmailExtractor,
    SkillsExtractor,
)


def example_1_parse_word_resume():
    """
    Example 1: Parse a Word resume using field-specific extractors.
    
    Demonstrates using the framework with default configuration.
    """
    print("=" * 60)
    print("Example 1: Parsing Word Resume")
    print("=" * 60)
    
    # Create the framework with default extractors
    framework = ResumeParserFramework()
    
    print("\nSupported formats:", list(framework._parsers.keys()))
    
    # Example usage (replace with actual file)
    docx_path = "path/to/your/resume.docx"
    
    if os.path.exists(docx_path):
        result = framework.parse_resume(docx_path)
        print(f"\nName: {result.name}")
        print(f"Email: {result.email}")
        print(f"Skills: {', '.join(result.skills)}")
        print("\nJSON Output:")
        print(result.to_json())
    else:
        print(f"\nTo test: Create a .docx file and update the path")
        print(f"Usage: framework.parse_resume('{docx_path}')")


def example_2_parse_pdf_resume():
    """
    Example 2: Parse a PDF resume using field-specific extractors.
    
    Demonstrates using custom extractors.
    """
    print("\n" + "=" * 60)
    print("Example 2: Parsing PDF Resume with Custom Extractors")
    print("=" * 60)
    
    # Create custom extractors
    extractors = {
        "name": NameExtractor(),
        "email": EmailExtractor(),
        "skills": SkillsExtractor(use_llm=False),  # Keyword-based
    }
    
    # Create the framework with custom configuration
    framework = ResumeParserFramework(extractors=extractors)
    
    print("\nSupported formats:", list(framework._parsers.keys()))
    
    # Example usage
    pdf_path = "path/to/your/resume.pdf"
    
    if os.path.exists(pdf_path):
        result = framework.parse_resume(pdf_path)
        print(f"\nName: {result.name}")
        print(f"Email: {result.email}")
        print(f"Skills ({len(result.skills)} found):")
        for skill in result.skills[:10]:
            print(f"  - {skill}")
    else:
        print(f"\nTo test: Create a .pdf file and update the path")
        print(f"Usage: framework.parse_resume('{pdf_path}')")


def example_3_direct_text_extraction():
    """
    Example 3: Extract information from text directly.
    
    Demonstrates using extractors without file parsing.
    """
    print("\n" + "=" * 60)
    print("Example 3: Direct Text Extraction")
    print("=" * 60)
    
    # Sample resume text
    sample_text = """
    John Smith
    Senior Software Engineer
    
    Contact Information:
    Email: john.smith@gmail.com
    Phone: +1 (555) 123-4567
    
    TECHNICAL SKILLS
    Programming: Python, JavaScript, TypeScript, Go
    Frameworks: React, Django, FastAPI, Node.js
    Cloud: AWS, Docker, Kubernetes
    Databases: PostgreSQL, MongoDB, Redis
    Other: Machine Learning, CI/CD, Agile, Git
    
    EXPERIENCE
    Senior Software Engineer at TechCorp (2020 - Present)
    - Led development of microservices architecture
    - Implemented ML pipeline for recommendation system
    """
    
    # Create extractors
    extractors = {
        "name": NameExtractor(),
        "email": EmailExtractor(),
        "skills": SkillsExtractor(use_llm=False),
    }
    
    # Create coordinator
    resume_extractor = ResumeExtractor(extractors)
    
    # Extract from text
    result = resume_extractor.extract(sample_text)
    
    print("\n--- Extracted Information ---")
    print(f"Name: {result.name}")
    print(f"Email: {result.email}")
    print(f"\nSkills ({len(result.skills)} found):")
    for skill in sorted(result.skills):
        print(f"  - {skill}")
    
    print("\n--- JSON Output ---")
    print(result.to_json())


def main():
    """Run all examples."""
    print("\n" + "#" * 60)
    print("#  Resume Parsing Framework - Usage Examples")
    print("#" * 60)
    
    example_1_parse_word_resume()
    example_2_parse_pdf_resume()
    example_3_direct_text_extraction()
    
    print("\n" + "=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
