from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from catalogue.interface import Product
from retrieval.interface import Passage


@dataclass
class Draft:
    """What the AI writes and what passages it's using """
    text: str
    cited_ids: list[str] = field(default_factory=list)  # ids of the passages it used


class LLMGateway(ABC):
    """Sends requests to the AI and gets the answer back"""

    @abstractmethod
    def generate(self, products: list[Product], passages: list[Passage], need: str) -> Draft:
        """Asks the AI to explain the products"""