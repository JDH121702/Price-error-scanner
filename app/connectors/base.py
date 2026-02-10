from abc import ABC, abstractmethod
from typing import Iterable

from app.models import Listing, ResaleQuote


class ListingSource(ABC):
    name: str

    @abstractmethod
    def fetch_listings(self) -> Iterable[Listing]:
        raise NotImplementedError


class ResaleSource(ABC):
    name: str

    @abstractmethod
    def fetch_resale_quote(self, listing: Listing) -> ResaleQuote:
        raise NotImplementedError
