import re
from pathlib import Path

from catalogue.interface import CatalogueService
from retrieval.interface import Passage, RetrievalService

PROJECT_FOLDER = Path(__file__).parent.parent
HEADER_LINES = ("Product:", "Brand:", "Model code:", "Barcode:", "Source:", "Retrieved:")


def words_in(text: str) -> set[str]:
    """Splits text into lowercase words."""
    return set(re.findall(r"[a-z0-9]+", text.lower()))


class SpecSheetRetrieval(RetrievalService):
    """Reads the spec sheets for the scanned products and turns each line into a passage"""

    def __init__(self, catalogue: CatalogueService):
        self.catalogue = catalogue

    def search(self, need: str, product_ids: list[str], k: int = 5) -> list[Passage]:
        """Gives back up to k passages per product, with the ones that match the need first"""
        need_words = words_in(need)
        results = []
        for product_id in product_ids:
            product = self.catalogue.get_product(product_id)
            if product is None:
                continue
            passages = self.read_sheet(product.id, PROJECT_FOLDER / product.spec_sheet)
            passages.sort(key=lambda p: len(need_words & words_in(p.text)), reverse=True)
            results.extend(passages[:k])
        return results

    def read_sheet(self, product_id: str, sheet_path: Path) -> list[Passage]:
        """Turns each spec line in a sheet into a passage, keeping the source link"""
        source = ""
        passages = []
        lines = sheet_path.read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(lines, start=1):
            line = line.strip()
            if line.startswith("Source:"):
                source = line.removeprefix("Source:").strip()
            if not line or line.startswith(HEADER_LINES):
                continue
            passages.append(Passage(id=f"{product_id}-{number}", product_id=product_id, text=line, source=source))
        return passages