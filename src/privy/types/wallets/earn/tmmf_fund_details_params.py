# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from ..tmmf_chain import TmmfChain
from ...kyx_environment import KyxEnvironment

__all__ = ["TmmfFundDetailsParams"]


class TmmfFundDetailsParams(TypedDict, total=False):
    chain: TmmfChain
    """Chain to return the trade terms for. Without it, trade_terms is null."""

    environment: KyxEnvironment
    """Provider environment. Defaults to sandbox."""
