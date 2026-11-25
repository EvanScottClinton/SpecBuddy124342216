from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Passage:
    """A piece of text from a spec sheet"""
    id: str
    product_id: str
    text: str
    source: str


class RetrievalService(ABC):
    """Finds the useful parts of the spec sheets"""

    @abstractmethod
    def search(self, need: str, product_ids: list[str], k: int = 5) -> list[Passage]:
        """Gives back the k most useful passages for these products and the customer's need"""