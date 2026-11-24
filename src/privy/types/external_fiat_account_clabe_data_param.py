# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["ExternalFiatAccountClabeDataParam"]


class ExternalFiatAccountClabeDataParam(TypedDict, total=False):
    """Mexican CLABE account data for SPEI payouts."""

    account_number: Required[str]
    """The 18-digit CLABE account number."""

    type: Required[Literal["clabe"]]
