# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["UpdateConditionSetItemRequestBody"]


class UpdateConditionSetItemRequestBody(BaseModel):
    """Fields to update on a condition set item; at least one is required."""

    name: Optional[str] = None
    """
    New label for the item, unique within the condition set ignoring case, or `null`
    to remove it.
    """

    value: Optional[str] = None
    """New value for the item, which must not already exist in the condition set."""
