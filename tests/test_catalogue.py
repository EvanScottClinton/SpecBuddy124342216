from catalogue.json_catalogue import JsonCatalogue

catalogue = JsonCatalogue()


def test_finds_product_by_model_code():
    product = catalogue.lookup("601857-01")
    assert product.id == "dyson-airwrap-id"


def test_finds_product_when_code_typed_differently():
    assert catalogue.lookup("601857 01").id == "dyson-airwrap-id"
    assert catalogue.lookup("ec9155gr").id == "delonghi-specialista-arte"


def test_finds_product_by_barcode():
    product = catalogue.lookup("8017709186937")
    assert product.id == "smeg-tsf01-toaster"


def test_unknown_code_gives_none():
    assert catalogue.lookup("12345") is None


def test_empty_code_gives_none():
    assert catalogue.lookup("") is None
    assert catalogue.lookup("   ") is None


def test_get_product_by_id():
    product = catalogue.get_product("aarke-carbonator-pro")
    assert product.brand == "Aarke"


def test_get_product_unknown_id_gives_none():
    assert catalogue.get_product("not-a-real-product") is None



def test_list_products_only_has_products_staff_can_look_up():
    products = JsonCatalogue().list_products()
    assert len(products) > 0
    assert all(p.model_code or p.barcode for p in products)