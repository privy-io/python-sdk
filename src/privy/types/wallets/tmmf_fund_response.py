# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .tmmf_fund import TmmfFund
from .tmmf_provider import TmmfProvider
from .tmmf_fund_yield import TmmfFundYield
from .tmmf_fund_trade_terms import TmmfFundTradeTerms

__all__ = ["TmmfFundResponse"]


class TmmfFundResponse(BaseModel):
    """A tMMF fund's latest NAV, yields, and expense ratios.

    Fields read from the provider are null when that call fails.
    """

    expense_ratio: Optional[str] = None
    """Net expense ratio as a decimal, e.g.

    "0.0025" for 0.25%, or null without one or when the provider call fails.
    """

    fund: TmmfFund
    """Fund ticker, e.g. "WTGXX". Case-insensitive."""

    fund_assets_usd: Optional[str] = None
    """The fund's total assets under management in USD, as a decimal string.

    Null without a chain, or when the provider reports none.
    """

    gross_expense_ratio: Optional[str] = None
    """
    Expense ratio before fee waivers as a decimal, or null without one or when the
    provider call fails.
    """

    minimum_order_usd: str
    """Smallest USD amount a purchase must pay. Sales have no minimum."""

    nav_date: Optional[str] = None
    """Publication date of the NAV, e.g.

    "2026-09-25", or null without one or when the provider call fails.
    """

    nav_usd: Optional[str] = None
    """Latest published NAV per share in USD, or null when the provider call fails."""

    provider: TmmfProvider
    """The fund provider."""

    seven_day_effective_yield: Optional[TmmfFundYield] = None
    """A yield the provider published for a fund, and its date."""

    seven_day_yield: Optional[TmmfFundYield] = None
    """A yield the provider published for a fund, and its date."""

    trade_terms: Optional[TmmfFundTradeTerms] = None
    """The provider's trade terms for the fund on a chain, for each market."""
