from app.config import ScanConfig


def estimate_ebay_fees(resale_price: float, config: ScanConfig) -> float:
    percentage_fee = resale_price * (config.ebay_fee_percent / 100)
    return round(percentage_fee + config.ebay_fixed_fee_usd, 2)
