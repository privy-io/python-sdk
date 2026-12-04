# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["TmmfTradeTerms"]


class TmmfTradeTerms(BaseModel):
    """The provider's fee and share price for one side of a trade, in USDC."""

    fee_bps: str
    """The fee in basis points, e.g. "25" for 0.25%."""

    rate: str
    """The current price of a fund share in USDC, as a decimal string."""
