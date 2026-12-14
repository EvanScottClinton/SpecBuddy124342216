from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from catalogue.interface import Product


@dataclass
class Point:
    """One point in the explanation, with the ids and links of the spec sheet lines it came from."""
    text: str
    source_ids: list[str] = field(default_factory=list)
    source_urls: list[str] = field(default_factory=list)


@dataclass
class Result:
    """The full explanation that it shows to staff"""
    summary: str
    points: list[Point] = field(default_factory=list)
    status: str = "ok"


class ExplanationService(ABC):
    """Explains one product, or compares the two"""

    @abstractmethod
    def explain(self, products: list[Product], need: str = "") -> Result:
        """Gives the key specs for one product or the differences between two"""