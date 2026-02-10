# Price Error Scanner

Price Error Scanner is a lightweight web app that lets you press a button to scan major retailers for potential price errors and cross-check resale prices on eBay. The current implementation is intentionally **API-first and compliance-focused**: it ships with mock data so the UI and scanning workflow work out-of-the-box, while live connectors are defined as placeholders for official APIs.

## What it does

- Press **Scan Now** to run a scan.
- The backend aggregates retailer listings, estimates eBay fees, and calculates net profit.
- Results are shown in a sortable table with profit and margin calculations.

## Why the connectors are mocked

Most retailers (Amazon, Walmart, Target, etc.) prohibit scraping and require approved APIs or partner programs. This project provides a clean architecture to plug in official APIs without violating terms of service. Use the placeholders to wire up approved endpoints for your accounts.

## Tech stack

- FastAPI backend
- Vanilla HTML + CSS + JS front end

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://localhost:8000`.

## How to use

1. Start the server with `uvicorn app.main:app --reload`.
2. Open the web UI at `http://localhost:8000`.
3. Click **Scan Now** to run the scan.
4. Review the results table for opportunities, net profit, and margin.

The scan endpoint is also available directly at `POST /api/scan`, which returns JSON with `count` and `opportunities`.

## Configuration

Environment variables you can add when wiring official APIs:

- `AMAZON_API_KEY`
- `WALMART_API_KEY`
- `TARGET_API_KEY`
- `EBAY_API_KEY`

Thresholds can be tuned in `app/config.py`.

## Notes on compliance

This project does **not** scrape retailer websites. The included connectors are mocked, and the architecture is designed for official APIs or partner data feeds. Avoid scraping or bypassing rate limits. The provided mock data lets you validate the workflow safely before connecting real data sources.
