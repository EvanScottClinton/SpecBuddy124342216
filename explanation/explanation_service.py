import re

from catalogue.interface import Product
from explanation.interface import ExplanationService, Point, Result
from llm_gateway.interface import LLMGateway
from monitoring.logging_setup import get_logger
from privacy_filter.interface import PrivacyFilter
from retrieval.interface import Passage, RetrievalService

MAX_PASSAGES = 50
TAGS_AT_END = re.compile(r"(\s*\[[^\]]+\])+\s*$")
ONE_TAG = re.compile(r"\[([^\]]+)\]")
log = get_logger("explanation")


def clean_line(line: str) -> str:
    """Takes off bullet points and bold marks the AI might add"""
    return line.replace("**", "").strip().lstrip("-*• ").strip()


def find_sources(line: str) -> tuple[str, list[str]]:
    """Splits a point into its text and the source ids at the end of it"""
    tags = TAGS_AT_END.search(line)
    if tags is None:
        return line, []
    ids = []
    for inside in ONE_TAG.findall(tags.group(0)):
        ids += [part.strip() for part in inside.split(",") if part.strip()]
    return line[:tags.start()].strip(), ids


class SpecBuddyExplanation(ExplanationService):
    """Runs the main feature, cleans the need, gets passages, asks the AI, and checks every point has a source"""

    def __init__(self, privacy_filter: PrivacyFilter, retrieval: RetrievalService, llm: LLMGateway):
        self.privacy_filter = privacy_filter
        self.retrieval = retrieval
        self.llm = llm

    def explain(self, products: list[Product], need: str = "") -> Result:
        """Gives the key specs for one product, or the differences between two"""
        if not products or len(products) > 2:
            return Result(summary="Please scan one or two products.", status="invalid")

        clean_need = self.privacy_filter.redact(need).clean_text
        passages = self.retrieval.search(clean_need, [p.id for p in products], k=MAX_PASSAGES)

        try:
            draft = self.llm.generate(products, passages, clean_need)
        except Exception as error:
            log.warning("AI failed (%s), showing spec passages instead", error)
            return self.fallback(passages)

        return self.check_sources(draft.text, passages)

    def check_sources(self, text: str, passages: list[Passage]) -> Result:
        """Keeps only points whose sources are all real passages, anything else is thrown away"""
        real_ids = {p.id for p in passages}
        summary = ""
        points = []
        for line in text.splitlines():
            line = clean_line(line)
            if not line:
                continue
            if line.startswith("SUMMARY:"):
                summary = line.removeprefix("SUMMARY:").strip()
                continue
            if "could not confirm" in line.lower():
                points.append(Point(text=line))
                continue
            point_text, ids = find_sources(line)
            if not ids or any(i not in real_ids for i in ids):
                log.warning("Removed a point with no real source: %s", line)
                continue
            points.append(Point(text=point_text, source_ids=ids))
        return Result(summary=summary, points=points, status="ok")

    def fallback(self, passages: list[Passage]) -> Result:
        """Used when the AI fails, shows the spec sheet lines as they are"""
        points = [Point(text=p.text, source_ids=[p.id]) for p in passages]
        return Result(summary="The AI isn't available right now, so here are the spec sheet details.",
                      points=points, status="degraded")