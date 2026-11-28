from catalogue.json_catalogue import JsonCatalogue
from explanation.explanation_service import SpecBuddyExplanation
from llm_gateway.mock_llm import MockLLM
from privacy_filter.regex_privacy_filter import RegexPrivacyFilter
from retrieval.spec_sheet_retrieval import SpecSheetRetrieval

catalogue = JsonCatalogue()
toaster = catalogue.get_product("smeg-tsf01-toaster")
other_toaster = catalogue.get_product("delonghi-eclettica-toaster")
kettle = catalogue.get_product("delonghi-eclettica-kettle")


def make_service(llm):
    return SpecBuddyExplanation(RegexPrivacyFilter(), SpecSheetRetrieval(catalogue), llm)


class SpyLLM(MockLLM):
    """A mock AI that remembers what need it was given, so we can check it was cleaned."""
    def generate(self, products, passages, need):
        self.seen_need = need
        return super().generate(products, passages, need)


def test_one_product_gives_points_with_sources():
    result = make_service(MockLLM()).explain([toaster])
    assert result.status == "ok"
    assert result.summary != ""
    assert len(result.points) > 0
    assert all(point.source_ids for point in result.points)


def test_two_products_get_points_from_both():
    result = make_service(MockLLM()).explain([toaster, other_toaster])
    sources = [s for point in result.points for s in point.source_ids]
    assert any(s.startswith(toaster.id) for s in sources)
    assert any(s.startswith(other_toaster.id) for s in sources)


def test_made_up_point_is_removed():
    result = make_service(MockLLM(add_made_up_point=True)).explain([toaster])
    assert not any("free gift" in point.text for point in result.points)


def test_ai_failure_shows_spec_passages_instead():
    result = make_service(MockLLM(fail=True)).explain([toaster])
    assert result.status == "degraded"
    assert len(result.points) > 0


def test_personal_details_removed_before_ai_sees_them():
    spy = SpyLLM()
    make_service(spy).explain([toaster], "for Mrs Murphy, 087 123 4567")
    assert "087" not in spy.seen_need
    assert "Murphy" not in spy.seen_need


def test_no_products_is_invalid():
    assert make_service(MockLLM()).explain([]).status == "invalid"


def test_three_products_is_invalid():
    assert make_service(MockLLM()).explain([toaster, other_toaster, kettle]).status == "invalid"


def test_could_not_confirm_lines_are_kept():
    service = make_service(MockLLM())
    result = service.check_sources("SUMMARY: Kettle\nCapacity: could not confirm from spec sheets", [])
    assert len(result.points) == 1