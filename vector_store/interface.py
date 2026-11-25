from abc import ABC, abstractmethod

from retrieval.interface import Passage


class VectorStore(ABC):
    """Stores spec sheet passages so they can be searched.
    Deferred, not built in the prototype."""

    @abstractmethod
    def add(self, passages: list[Passage]) -> None:
        """Saves passages so they can be searched later"""

    @abstractmethod
    def find_similar(self, text: str, product_ids: list[str], k: int = 5) -> list[Passage]:
        """Finds the passages most similar to the text"""