# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .tmmf_trade_terms import TmmfTradeTerms

__all__ = ["TmmfMarketTradeTerms"]


class TmmfMarketTradeTerms(BaseModel):
    """The provider's trade terms for each side of a trade in one market."""

    deposit: Optional[TmmfTradeTerms] = None
    """The provider's fee and share price for one side of a trade, in USDC."""

    withdraw: Optional[TmmfTradeTerms] = None
    """The provider's fee and share price for one side of a trade, in USDC."""
