from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BuyerInfo:
    first_name: str
    last_name: str
    postal_code: str
