import pytest

from catalogue.json_catalogue import JsonCatalogue
from llm_gateway.factory import create_llm_gateway
from llm_gateway.mock_llm import MockLLM
from retrieval.spec_sheet_retrieval import SpecSheetRetrieval

catalogue = JsonCatalogue()
retrieval = SpecSheetRetrieval(catalogue)
toaster = catalogue.get_product("smeg-tsf01-toaster")
other_toaster = catalogue.get_product("delonghi-eclettica-toaster")


def test_config_file_picks_the_mock():
    assert isinstance(create_llm_gateway(), MockLLM)


def test_unknown_provider_gives_clear_error():
    with pytest.raises(ValueError):
        create_llm_gateway({"provider": "not-a-real-ai"})


def test_answer_starts_with_summary_and_points_have_sources():
    passages = retrieval.search("", [toaster.id], k=10)
    draft = MockLLM().generate([toaster], passages, "")
    lines = draft.text.splitlines()
    assert lines[0].startswith("SUMMARY:")
    assert all(line.endswith("]") for line in lines[1:])


def test_only_cites_passages_it_was_given():
    passages = retrieval.search("", [toaster.id], k=10)
    draft = MockLLM().generate([toaster], passages, "")
    given_ids = {p.id for p in passages}
    assert set(draft.cited_ids) <= given_ids


def test_two_products_both_get_points():
    passages = retrieval.search("", [toaster.id, other_toaster.id], k=10)
    draft = MockLLM().generate([toaster, other_toaster], passages, "")
    assert any(i.startswith(toaster.id) for i in draft.cited_ids)
    assert any(i.startswith(other_toaster.id) for i in draft.cited_ids)


def test_fail_switch_pretends_ai_timed_out():
    with pytest.raises(TimeoutError):
        MockLLM(fail=True).generate([toaster], [], "")


def test_made_up_point_switch_adds_fake_line():
    draft = MockLLM(add_made_up_point=True).generate([toaster], [], "")
    assert "[made-up-source]" in draft.text