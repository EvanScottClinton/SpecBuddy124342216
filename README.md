# SpecBuddy

SpecBuddy helps sales staff explain products to customers. Enter the barcode or model code of one or two products, and it shows the key specs, or the differences between them, using only the manufacturers' spec sheets. Every point shows where it came from.

This is the Deliverable 2 prototype and the AI is a mock for now and will be replaced with a real one in Deliverable 3.

## How to install

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## How to run

```
python app.py
```

Then open http://127.0.0.1:5000

Codes to try:
- `601857-01` – Dyson Airwrap i.d.
- `492467-01` – Dyson Airwrap Co-anda2x (try both together to compare)
- `8017709186937` – Smeg toaster barcode
- `12345` – shows "Code not recognised"

## How to test

```
pytest
```

## How the code is organised

Each folder is one part of the architecture diagram. Each has an `interface.py` (what it does) and a file that does the work. `app.py` connects them all.

- `staff_app` – the web pages
- `api_gateway` – the Flask routes
- `explanation` – the main feature
- `catalogue` – finds products by code
- `retrieval` – gets the spec sheet lines
- `privacy_filter` – removes personal details
- `llm_gateway` – the AI (mock for now, set in `config.json`)
- `auth`, `stock_price` – pretend versions with made-up data
- `vector_store`, `analytics` – not built yet, interface only
- `monitoring` – logging
- `tests` – automated tests

## Notes

- Product specs come from the manufacturers' websites. Sources are in `catalogue/data/SOURCES.md`.
- Prices and stock are made up. No personal or company data is used.