# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .tmmf_market_trade_terms import TmmfMarketTradeTerms

__all__ = ["TmmfFundTradeTerms"]


class TmmfFundTradeTerms(BaseModel):
    """The provider's trade terms for the fund on a chain, for each market."""

    primary: TmmfMarketTradeTerms
    """The provider's trade terms for each side of a trade in one market."""

    secondary: TmmfMarketTradeTerms
    """The provider's trade terms for each side of a trade in one market."""
