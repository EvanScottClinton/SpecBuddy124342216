from app import create_app
from auth.mock_auth import DEMO_TOKEN

client = create_app().test_client()
TOKEN = {"X-Staff-Token": DEMO_TOKEN}


def test_scan_page_loads():
    response = client.get("/")
    assert response.status_code == 200
    assert b"SpecBuddy" in response.data


def test_known_code_shows_results_page():
    response = client.post("/", data={"code1": "601857-01", "code2": "", "need": ""})
    assert b"Results" in response.data
    assert b"Product confirmed" in response.data


def test_unknown_code_shows_message():
    response = client.post("/", data={"code1": "12345", "code2": "", "need": ""})
    assert b"Code not recognised" in response.data


def test_api_needs_staff_token():
    response = client.get("/products?code=601857-01")
    assert response.status_code == 401


def test_api_finds_product_with_token():
    response = client.get("/products?code=601857-01", headers=TOKEN)
    assert response.status_code == 200
    assert response.get_json()["id"] == "dyson-airwrap-id"


def test_api_explanation_with_token():
    response = client.post("/explanations", json={"codes": ["601857-01", "492467-01"], "need": ""}, headers=TOKEN)
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"