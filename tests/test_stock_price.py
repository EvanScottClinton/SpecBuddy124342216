from catalogue.json_catalogue import JsonCatalogue
from stock_price.mock_stock_price import MockStockPrice

stock = MockStockPrice()


def test_gives_price_and_stock_for_a_product():
    info = stock.get("smeg-tsf01-toaster")
    assert info.price == 170.00
    assert info.in_stock is True


def test_out_of_stock_product():
    info = stock.get("dyson-v10-konical")
    assert info.in_stock is False


def test_unknown_product_gives_none():
    assert stock.get("not-a-real-product") is None


def test_every_catalogue_product_has_a_price():
    for product in JsonCatalogue().products:
        assert stock.get(product.id) is not None