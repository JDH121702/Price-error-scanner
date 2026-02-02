from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


SourceName = Literal["amazon", "walmart", "target", "mock"]


class Listing(BaseModel):
    source: SourceName
    title: str
    price: float
    product_url: HttpUrl
    fetched_at: datetime = Field(default_factory=datetime.utcnow)


class ResaleQuote(BaseModel):
    source: Literal["ebay", "mock"]
    median_price: float
    listing_url: HttpUrl


class Opportunity(BaseModel):
    title: str
    buy_source: SourceName
    buy_price: float
    buy_url: HttpUrl
    resale_price: float
    resale_url: HttpUrl
    net_profit: float
    margin_percent: float
    fees_estimate: float
    shipping_estimate: float
