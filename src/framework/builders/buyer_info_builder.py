from __future__ import annotations

from framework.models.buyer_info import BuyerInfo


class BuyerInfoBuilder:
    def __init__(self, first_name: str = "", last_name: str = "", postal_code: str = "") -> None:
        self.first_name = first_name
        self.last_name = last_name
        self.postal_code = postal_code

    @classmethod
    def default_buyer(cls) -> "BuyerInfoBuilder":
        return cls(first_name="Alan", last_name="Pratt", postal_code="1234")

    def build(self) -> BuyerInfo:
        return BuyerInfo(
            first_name=self.first_name,
            last_name=self.last_name,
            postal_code=self.postal_code,
        )
