from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.scanner import PriceScanner

app = FastAPI(title="Price Error Scanner")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
def index() -> HTMLResponse:
    with open("static/index.html", "r", encoding="utf-8") as file:
        return HTMLResponse(file.read())


@app.post("/api/scan")
def scan_prices() -> dict:
    scanner = PriceScanner()
    opportunities = scanner.scan()
    return {
        "count": len(opportunities),
        "opportunities": [item.model_dump() for item in opportunities],
    }
