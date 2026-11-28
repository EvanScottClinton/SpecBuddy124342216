from catalogue.json_catalogue import JsonCatalogue
from retrieval.spec_sheet_retrieval import SpecSheetRetrieval

retrieval = SpecSheetRetrieval(JsonCatalogue())


def test_gives_passages_for_a_product():
    passages = retrieval.search("", ["smeg-tsf01-toaster"], k=100)
    assert len(passages) > 0
    assert all(p.product_id == "smeg-tsf01-toaster" for p in passages)


def test_header_lines_are_not_passages():
    passages = retrieval.search("", ["smeg-tsf01-toaster"], k=100)
    assert not any(p.text.startswith("Source:") for p in passages)


def test_every_passage_has_its_source_link():
    passages = retrieval.search("", ["smeg-tsf01-toaster"], k=100)
    assert all(p.source.startswith("https://") for p in passages)


def test_need_puts_matching_line_first():
    passages = retrieval.search("slot width", ["smeg-tsf01-toaster"], k=3)
    assert passages[0].text.startswith("Slot width")


def test_k_limits_passages_per_product():
    passages = retrieval.search("", ["smeg-tsf01-toaster", "delonghi-eclettica-toaster"], k=2)
    assert len(passages) == 4


def test_unknown_product_is_skipped():
    assert retrieval.search("", ["not-a-real-product"]) == []