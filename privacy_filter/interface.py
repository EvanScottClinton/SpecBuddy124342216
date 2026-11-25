from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class RedactResult:
    """The cleaned text and what got removed"""
    clean_text: str
    removed: list[str] = field(default_factory=list)


class PrivacyFilter(ABC):
    """Removes personal details from text."""

    @abstractmethod
    def redact(self, text: str) -> RedactResult:
        """Takes out names, phone numbers and emails"""