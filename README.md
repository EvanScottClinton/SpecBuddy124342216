# SpecBuddy

SpecBuddy helps sales staff explain products to customers. Scan, type or pick one or two products, and it uses an AI (Google Gemini) to show the key specs, or the differences between them, using only the manufacturers' spec sheets. Every point links to where it came from.

This is the Deliverable 3 prototype, Evan Clinton (124342216).

## How to install

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Add a Gemini API key

1. Get a free key at https://aistudio.google.com/app/apikey
2. Copy `.env.example` to a new file called `.env`
3. Put your key in it: `GEMINI_API_KEY=your-key-here`

No key? SpecBuddy still runs, it just uses the mock AI instead.

## How to run

```
python app.py
```

Then open http://127.0.0.1:5000

You can type a code, click a code box to pick a product from the dropdown, or click Scan barcode to use the webcam

Codes to try:

**Hair stylers**
- `601857-01` – Dyson Airwrap i.d.
- `492467-01` – Dyson Airwrap Co-anda2x

**Vacuums**
- `594594-01` – Dyson V10 Submarine
- `419633-01` – Dyson V10 Konical

**Coffee machines**
- `EC9155.GR` – De'Longhi La Specialista Arte
- `EC9455.M` – De'Longhi La Specialista Touch

**Kettles**
- `KBX3016.AZ` – De'Longhi Argento Flora
- `KBY3001.W` – De'Longhi Eclettica

**Sparkling water makers**
- `AAC3-BLACK` – Aarke Carbonator 3
- Aarke Carbonator Pro – no published code yet, so it can't be looked up

**Hand blenders**
- `HBM40.004WH` – Kenwood Triblade XL
- `MQ7045X` – Braun MultiQuick 7

**Toasters**
- `TSF01CRUK` – Smeg 50's Style Toaster (barcode `8017709186937`)
- `CTY4003.BG` – De'Longhi Eclettica Toaster

**Other**
- `12345` – shows "Code not recognised"

Try two from the same group together to compare them.

## How to test

```
pytest
```

The tests always use the mock AI, so they are fast, free and give the same result every time.

## How the code is organised

Each folder is one part of the architecture diagram. Each has an `interface.py` (what it does) and a file that does the work. `app.py` connects them all.

- `staff_app` – the web pages, barcode scanner and product dropdown
- `api_gateway` – the Flask routes
- `explanation` – the main feature, and checks every point has a real source
- `catalogue` – finds products by code
- `retrieval` – gets the spec sheet lines
- `privacy_filter` – removes personal details
- `llm_gateway` – the AI (Gemini or the mock, set in `config.json`)
- `auth`, `stock_price` – pretend versions with made-up data
- `vector_store`, `analytics` – not built yet, interface only
- `monitoring` – logging
- `tests` – automated tests

## Notes

- Product specs come from the manufacturers' websites. Sources are in `catalogue/data/SOURCES.md`
- Prices and stock are made up. No personal or company data is used
- To change the AI model, change `"model"` in `llm_gateway/config.json`. No other code needs to change