import json
from pathlib import Path
from typing import Optional

from llm_gateway.interface import LLMGateway
from llm_gateway.mock_llm import MockLLM

CONFIG_FILE = Path(__file__).parent / "config.json"


def load_config(path: Path = CONFIG_FILE) -> dict:
    """Reads the mock AI's settings from config.json"""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def create_llm_gateway(config: Optional[dict] = None) -> LLMGateway:
    """Gives back the AI named in the config, only the mock is built so far, the real AI comes in D3"""
    config = config or load_config()
    provider = config["provider"]

    if provider == "mock":
        return MockLLM()

    raise ValueError(f"AI provider '{provider}' is not set up yet")