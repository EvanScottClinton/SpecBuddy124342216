from typing import Optional

from stock_price.interface import StockInfo, StockPriceService

FAKE_STOCK = {
    "dyson-airwrap-id": StockInfo(price=450.00, in_stock=True),
    "dyson-airwrap-coanda2x": StockInfo(price=600.00, in_stock=True),
    "dyson-v10-submarine": StockInfo(price=500.00, in_stock=True),
    "dyson-v10-konical": StockInfo(price=400.00, in_stock=False),
    "delonghi-specialista-arte": StockInfo(price=550.00, in_stock=True),
    "delonghi-specialista-touch": StockInfo(price=900.00, in_stock=True),
    "delonghi-argento-flora-kettle": StockInfo(price=90.00, in_stock=True),
    "delonghi-eclettica-kettle": StockInfo(price=110.00, in_stock=True),
    "aarke-carbonator-3": StockInfo(price=230.00, in_stock=True),
    "aarke-carbonator-pro": StockInfo(price=380.00, in_stock=False),
    "kenwood-triblade-xl": StockInfo(price=80.00, in_stock=True),
    "braun-multiquick-7": StockInfo(price=120.00, in_stock=True),
    "smeg-tsf01-toaster": StockInfo(price=170.00, in_stock=True),
    "delonghi-eclettica-toaster": StockInfo(price=130.00, in_stock=True),
}


class MockStockPrice(StockPriceService):
    """Pretend stock and price service that uses made-up data"""

    def get(self, product_id: str) -> Optional[StockInfo]:
        """Gives back the made-up price and stock, or None if the product isn't listed"""
        return FAKE_STOCK.get(product_id)