from dataclasses import dataclass


@dataclass
class Item:
    name: str
    description: str | None = None
    price: float | None = None
