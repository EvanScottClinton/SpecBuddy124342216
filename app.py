from flask import Flask

from api_gateway.routes import create_routes
from auth.mock_auth import MockAuth
from catalogue.json_catalogue import JsonCatalogue
from explanation.explanation_service import SpecBuddyExplanation
from llm_gateway.factory import create_llm_gateway
from privacy_filter.regex_privacy_filter import RegexPrivacyFilter
from retrieval.spec_sheet_retrieval import SpecSheetRetrieval
from stock_price.mock_stock_price import MockStockPrice


def create_app() -> Flask:
    """Builds the app and plugs all the parts together, this is the only place that picks which version of each part is used"""
    app = Flask(__name__, template_folder="staff_app/templates", static_folder="staff_app/static")

    catalogue = JsonCatalogue()
    explanation = SpecBuddyExplanation(
        privacy_filter=RegexPrivacyFilter(),
        retrieval=SpecSheetRetrieval(catalogue),
        llm=create_llm_gateway(),
    )

    app.register_blueprint(create_routes(catalogue, explanation, MockStockPrice(), MockAuth()))
    return app


if __name__ == "__main__":
    create_app().run(debug=True)