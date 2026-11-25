from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    """Product in the catalogue"""
    id: str
    name: str
    brand: str
    category: str
    barcode: str
    model_code: str
    spec_sheet: str


class CatalogueService(ABC):
    """Gets product"""

    @abstractmethod
    def lookup(self, code: str) -> Optional[Product]:
        """Find it by barcode or model code"""

    @abstractmethod
    def get_product(self, product_id: str) -> Optional[Product]:
        """Find product by ID"""