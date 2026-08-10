from dataclasses import dataclass
from decimal import Decimal


@dataclass(slots=True)
class Item:
    name: str
    description: str
    price: Decimal
    currency: str
