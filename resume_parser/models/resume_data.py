"""ResumeData dataclass for encapsulating extracted resume fields."""

from dataclasses import dataclass, asdict
from typing import List
import json


@dataclass
class ResumeData:
    """Data class to encapsulate the three resume fields."""
    
    name: str
    email: str
    skills: List[str]
    
    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return asdict(self)
    
    def to_json(self, indent: int = 2) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=indent)



