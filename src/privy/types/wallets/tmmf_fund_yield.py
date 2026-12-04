# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["TmmfFundYield"]


class TmmfFundYield(BaseModel):
    """A yield the provider published for a fund, and its date."""

    date: str
    """Date of the yield, e.g. "2026-10-29"."""

    value: str
    """The yield as a decimal, e.g. "0.0374" for 3.74%."""
