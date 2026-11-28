from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class StockInfo:
    """The price and stock for one product"""
    price: float
    in_stock: bool


class StockPriceService(ABC):
    """Gets prices and stock levels"""

    @abstractmethod
    def get(self, product_id: str) -> Optional[StockInfo]:
        """Gets the price and stock for a product or none if it isn't listed"""