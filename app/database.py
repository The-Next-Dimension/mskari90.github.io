from dataclasses import dataclass, field
from typing import Any


@dataclass
class InMemoryStore:
    items: dict[int, dict[str, Any]] = field(default_factory=dict)
    next_id: int = 1


store = InMemoryStore()
