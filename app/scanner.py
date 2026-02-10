from typing import Iterable, List

from app.config import DEFAULT_CONFIG, ScanConfig
from app.fees import estimate_ebay_fees
from app.models import Listing, Opportunity

from app.connectors.base import ListingSource, ResaleSource
from app.connectors.mock import MockEbay, MockRetailer


class PriceScanner:
    def __init__(
        self,
        listing_sources: Iterable[ListingSource] | None = None,
        resale_source: ResaleSource | None = None,
        config: ScanConfig = DEFAULT_CONFIG,
    ) -> None:
        self.listing_sources = list(listing_sources or [MockRetailer()])
        self.resale_source = resale_source or MockEbay()
        self.config = config

    def scan(self) -> List[Opportunity]:
        opportunities: List[Opportunity] = []
        for source in self.listing_sources:
            for listing in source.fetch_listings():
                opportunity = self._evaluate_listing(listing)
                if opportunity:
                    opportunities.append(opportunity)
        return sorted(opportunities, key=lambda item: item.net_profit, reverse=True)

    def _evaluate_listing(self, listing: Listing) -> Opportunity | None:
        resale = self.resale_source.fetch_resale_quote(listing)
        fees = estimate_ebay_fees(resale.median_price, self.config)
        shipping = self.config.default_shipping_usd
        net_profit = resale.median_price - listing.price - fees - shipping
        margin_percent = (net_profit / listing.price) * 100

        if net_profit < self.config.minimum_profit_usd:
            return None
        if margin_percent < self.config.minimum_margin_percent:
            return None

        return Opportunity(
            title=listing.title,
            buy_source=listing.source,
            buy_price=listing.price,
            buy_url=listing.product_url,
            resale_price=resale.median_price,
            resale_url=resale.listing_url,
            net_profit=round(net_profit, 2),
            margin_percent=round(margin_percent, 2),
            fees_estimate=fees,
            shipping_estimate=shipping,
        )
