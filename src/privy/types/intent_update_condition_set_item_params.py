# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["IntentUpdateConditionSetItemParams"]


class IntentUpdateConditionSetItemParams(TypedDict, total=False):
    condition_set_id: Required[str]

    name: Optional[str]
    """
    New label for the item, unique within the condition set ignoring case, or `null`
    to remove it.
    """

    value: str
    """New value for the item, which must not already exist in the condition set."""

    privy_request_expiry: Annotated[str, PropertyInfo(alias="privy-request-expiry")]
    """Request expiry.

    Value is a Unix timestamp in milliseconds representing the deadline by which the
    request must be processed.
    """
