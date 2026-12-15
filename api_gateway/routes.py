from dataclasses import asdict

from flask import Blueprint, jsonify, render_template, request

from auth.interface import AuthService
from catalogue.interface import CatalogueService
from explanation.interface import ExplanationService
from stock_price.interface import StockPriceService


def create_routes(catalogue: CatalogueService, explanation: ExplanationService,
                  stock: StockPriceService, auth: AuthService) -> Blueprint:
    """Sets up the staff page and the API routes. Every route talks to the other parts only through their interfaces"""
    routes = Blueprint("api_gateway", __name__)

    def find_products(codes: list[str]):
        """Looks up each code typed in, gives back the products found and any codes not recognised."""
        products, unknown = [], []
        for code in codes:
            if not code.strip():
                continue
            product = catalogue.lookup(code)
            if product is None:
                unknown.append(code)
            else:
                products.append(product)
        return products, unknown

    @routes.route("/", methods=["GET", "POST"])
    def home():
        """The staff page, the page acts as the demo staff user, since login is mocked"""
        all_products = catalogue.list_products()
        if request.method == "GET":
            return render_template("index.html", all_products=all_products)
        codes = [request.form.get("code1", ""), request.form.get("code2", "")]
        need = request.form.get("need", "")
        products, unknown = find_products(codes)
        if unknown or not products:
            return render_template("index.html", error=True, unknown=unknown, codes=codes, need=need,
                                   all_products=all_products)
        result = explanation.explain(products, need)
        prices = {p.id: stock.get(p.id) for p in products}
        return render_template("results.html", products=products, result=result, prices=prices)

    @routes.route("/products")
    def get_product():
        """API: look up a product, e.g. /products?code=601857-01"""
        if auth.verify(request.headers.get("X-Staff-Token", "")) is None:
            return jsonify(error="Not logged in"), 401
        product = catalogue.lookup(request.args.get("code", ""))
        if product is None:
            return jsonify(error="Code not recognised"), 404
        return jsonify(asdict(product))

    @routes.route("/explanations", methods=["POST"])
    def post_explanation():
        """API: send {"codes": [...], "need": "..."} and get the explanation back"""
        if auth.verify(request.headers.get("X-Staff-Token", "")) is None:
            return jsonify(error="Not logged in"), 401
        body = request.get_json(silent=True) or {}
        products, unknown = find_products(body.get("codes", []))
        if unknown:
            return jsonify(error="Code not recognised", codes=unknown), 404
        result = explanation.explain(products, body.get("need", ""))
        return jsonify(asdict(result))

    return routes