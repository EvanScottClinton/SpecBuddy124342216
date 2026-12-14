import json
import os
from pathlib import Path

from dotenv import load_dotenv

from llm_gateway.gemini_llm import GeminiLLM
from llm_gateway.interface import LLMGateway
from llm_gateway.mock_llm import MockLLM
from monitoring.logging_setup import get_logger

CONFIG_FILE = Path(__file__).parent / "config.json"
log = get_logger("llm_gateway")


def load_config() -> dict:
    """Reads config.json"""
    with open(CONFIG_FILE, encoding="utf-8") as file:
        return json.load(file)


def create_llm_gateway(config: dict | None = None) -> LLMGateway:
    """Picks which AI to use from the config and the rest of the app never needs to know which one"""
    if config is None:
        config = {"provider": "mock"} if os.getenv("SPECBUDDY_USE_MOCK") == "1" else load_config()
    provider = config.get("provider")

    if provider == "mock":
        return MockLLM()

    if provider == "gemini":
        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            log.warning("No GEMINI_API_KEY in .env, using the mock AI instead")
            return MockLLM()
        return GeminiLLM(api_key, config["model"], config["prompt_file"], config["timeout_seconds"])

    raise ValueError(f"Unknown AI provider: {provider}")