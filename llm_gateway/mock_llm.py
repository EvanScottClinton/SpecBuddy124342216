from catalogue.interface import Product
from llm_gateway.interface import Draft, LLMGateway
from retrieval.interface import Passage


class MockLLM(LLMGateway):
    """Pretend AI for building and testing, gives back a predictable answer made from the passages"""

    def __init__(self, fail: bool = False, add_made_up_point: bool = False):
        self.fail = fail
        self.add_made_up_point = add_made_up_point

    def generate(self, products: list[Product], passages: list[Passage], need: str) -> Draft:
        """Writes up to 3 points per product each tagged with the passage id it came from"""
        if self.fail:
            raise TimeoutError("Mock AI did not respond")

        names = " and ".join(product.name for product in products)
        lines = [f"SUMMARY: Key specs for {names}."]
        used = []
        for product in products:
            used += [p for p in passages if p.product_id == product.id][:3]
        for passage in used:
            lines.append(f"{passage.text} [{passage.id}]")
        if self.add_made_up_point:
            lines.append("Comes with a free gift [made-up-source]")

        return Draft(text="\n".join(lines), cited_ids=[p.id for p in used])