from abc import ABC, abstractmethod
from utils.datamodels import Docstring

class BaseExtractor(ABC):
    @property
    @abstractmethod
    def suffix(self) -> list[str]:
        """File suffix (e.g., '.py')"""
        pass
    
    @abstractmethod
    def extract_docstrings(self, code: str) -> list[Docstring]:
        """Extract docstrings from a single file"""
        pass