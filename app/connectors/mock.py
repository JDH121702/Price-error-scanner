from typing import Iterable

from app.models import Listing, ResaleQuote

from .base import ListingSource, ResaleSource


class MockRetailer(ListingSource):
    name = "mock"

    def fetch_listings(self) -> Iterable[Listing]:
        return [
            Listing(
                source="mock",
                title="Noise-Cancelling Headphones",
                price=79.99,
                product_url="https://example.com/mock/headphones",
            ),
            Listing(
                source="mock",
                title="Robot Vacuum",
                price=129.0,
                product_url="https://example.com/mock/vacuum",
            ),
            Listing(
                source="mock",
                title="Espresso Machine",
                price=199.0,
                product_url="https://example.com/mock/espresso",
            ),
        ]


class MockEbay(ResaleSource):
    name = "mock"

    def fetch_resale_quote(self, listing: Listing) -> ResaleQuote:
        median_price = {
            "Noise-Cancelling Headphones": 139.99,
            "Robot Vacuum": 219.0,
            "Espresso Machine": 289.0,
        }.get(listing.title, listing.price * 1.6)
        return ResaleQuote(
            source="mock",
            median_price=median_price,
            listing_url="https://example.com/mock/ebay-listing",
        )
