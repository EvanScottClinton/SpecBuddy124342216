import re
from pathlib import Path

from google import genai
from google.genai import types

from catalogue.interface import Product
from llm_gateway.interface import Draft, LLMGateway
from retrieval.interface import Passage

PROJECT_FOLDER = Path(__file__).parent.parent
SOURCE_TAG = r"\[([^\]]+)\]"


def build_message(products: list[Product], passages: list[Passage], need: str) -> str:
    """Puts the products, the customer's need and the spec sheet lines into one message for the AI"""
    names = {product.id: product.name for product in products}
    lines = ["PRODUCTS:"]
    for product in products:
        lines.append(f"- {product.name} ({product.brand}, model code {product.model_code or 'none'})")
    lines.append("")
    lines.append(f"CUSTOMER NEED: {need or 'none given'}")
    lines.append("")
    lines.append("SPEC SHEET PASSAGES:")
    for passage in passages:
        lines.append(f"[{passage.id}] {names.get(passage.product_id, passage.product_id)}: {passage.text}")
    return "\n".join(lines)


class GeminiLLM(LLMGateway):
    """Asks Google's Gemini AI to write the explanation from the spec sheet"""

    def __init__(self, api_key: str, model: str, prompt_file: str, timeout_seconds: int):
        self.client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=timeout_seconds * 1000),
        )
        self.model = model
        self.instructions = (PROJECT_FOLDER / prompt_file).read_text(encoding="utf-8")

    def generate(self, products: list[Product], passages: list[Passage], need: str) -> Draft:
        """Sends the message to Gemini and gives back its answer"""
        response = self.client.models.generate_content(
            model=self.model,
            contents=build_message(products, passages, need),
            config=types.GenerateContentConfig(
                system_instruction=self.instructions,
                temperature=0.2,
            ),
        )
        text = response.text or ""
        if not text.strip():
            raise ValueError("Gemini sent back an empty answer")
        return Draft(text=text, cited_ids=re.findall(SOURCE_TAG, text))