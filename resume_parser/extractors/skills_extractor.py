"""Skills extractor using LLM-based strategy (Google Gemini)."""

import os
import json
from pathlib import Path
from typing import List

from dotenv import load_dotenv

from resume_parser.extractors.base import FieldExtractor

# Load .env file from project root
load_dotenv(Path(__file__).parent.parent.parent / ".env")


class SkillsExtractor(FieldExtractor):
    """Extracts skills using Google Gemini LLM.
    
    Requires GEMINI_API_KEY in .env file or environment variable.
    Falls back to keyword-based extraction if API is unavailable.
    """
    
    # Common technical skills for fallback extraction
    COMMON_SKILLS = [
        "Python", "Java", "JavaScript", "TypeScript", "C++", "C#", "Go", "Rust",
        "React", "Angular", "Vue", "Node.js", "Django", "Flask", "FastAPI",
        "SQL", "PostgreSQL", "MySQL", "MongoDB", "Redis",
        "AWS", "Azure", "GCP", "Docker", "Kubernetes",
        "Machine Learning", "Deep Learning", "NLP", "Computer Vision",
        "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy",
        "Git", "Linux", "REST API", "GraphQL", "Microservices",
        "Agile", "Scrum", "CI/CD", "DevOps", "LLM", "AI",
    ]
    
    def __init__(self, use_llm: bool = True):
        """
        Initialize the skills extractor.
        
        Args:
            use_llm: Whether to use LLM for extraction. Set False for testing.
        """
        self.use_llm = use_llm
        self._model = None
    
    @property
    def field_name(self) -> str:
        return "skills"
    
    def _init_llm(self):
        """Initialize the Gemini model if not already done."""
        if self._model is None:
            try:
                import google.generativeai as genai
                api_key = os.environ.get("GEMINI_API_KEY")
                if not api_key:
                    raise ValueError(
                        "GEMINI_API_KEY not found. "
                        "Please set it in .env file or as environment variable."
                    )
                genai.configure(api_key=api_key)
                self._model = genai.GenerativeModel("gemini-2.0-flash")
            except Exception as e:
                raise RuntimeError(f"Failed to initialize Gemini: {e}")
    
    def _extract_with_llm(self, text: str) -> List[str]:
        """Extract skills using Gemini LLM."""
        self._init_llm()
        
        prompt = f"""Extract technical and professional skills from this resume text.
Return ONLY a JSON array of skill strings, nothing else.
Example: ["Python", "Machine Learning", "AWS"]

Resume text:
{text[:4000]}"""  # Limit text length
        
        response = self._model.generate_content(prompt)
        response_text = response.text.strip()
        
        # Clean up response - remove markdown code blocks if present
        if response_text.startswith("```"):
            lines = response_text.split("\n")
            response_text = "\n".join(lines[1:-1])
        
        skills = json.loads(response_text)
        return skills if isinstance(skills, list) else []
    
    def _extract_with_keywords(self, text: str) -> List[str]:
        """Fallback: Extract skills using keyword matching."""
        text_lower = text.lower()
        found_skills = []
        
        for skill in self.COMMON_SKILLS:
            if skill.lower() in text_lower:
                found_skills.append(skill)
        
        return found_skills
    
    def extract(self, text: str) -> List[str]:
        """
        Extract skills from resume text.
        
        Args:
            text: Resume text content.
            
        Returns:
            List of extracted skills.
        """
        if self.use_llm:
            try:
                return self._extract_with_llm(text)
            except Exception as e:
                # Fallback to keyword extraction if LLM fails
                print(f"[LLM extraction failed: {e}] Using keyword fallback.")
        
        return self._extract_with_keywords(text)
