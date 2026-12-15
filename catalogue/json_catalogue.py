import json
from pathlib import Path
from typing import Optional

from catalogue.interface import CatalogueService, Product

PRODUCTS_FILE = Path(__file__).parent / "data" / "products.json"


def clean_code(code: str) -> str:
    """Gets rid of spaces, dashes and dots and makes it all capitals, so codes are easy to compare."""
    return code.replace(" ", "").replace("-", "").replace(".", "").upper()


class JsonCatalogue(CatalogueService):
    """The prototype catalogue. Reads the products from products.json."""

    def __init__(self, file_path: Path = PRODUCTS_FILE):
        with open(file_path, encoding="utf-8") as f:
            self.products = [Product(**item) for item in json.load(f)]

    def lookup(self, code: str) -> Optional[Product]:
        """Finds a product by barcode or model code, or gives back None if there's no match."""
        wanted = clean_code(code)
        if not wanted:
            return None
        for product in self.products:
            if wanted == clean_code(product.barcode) or wanted == clean_code(product.model_code):
                return product
        return None

    def get_product(self, product_id: str) -> Optional[Product]:
        """Finds a product by its id or gives back None if it doesn't exist."""
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def list_products(self) -> list[Product]:
        """Gives back every product that has a code staff can use, sorted by category then name."""
        usable = [p for p in self.products if p.model_code or p.barcode]
        return sorted(usable, key=lambda p: (p.category, p.name))