from pydantic import BaseModel


class ScanConfig(BaseModel):
    minimum_profit_usd: float = 25.0
    minimum_margin_percent: float = 15.0
    ebay_fee_percent: float = 13.25
    ebay_fixed_fee_usd: float = 0.30
    default_shipping_usd: float = 8.0
    max_results_per_source: int = 25


DEFAULT_CONFIG = ScanConfig()
