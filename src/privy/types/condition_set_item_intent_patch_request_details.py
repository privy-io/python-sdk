# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel
from .update_condition_set_item_request_body import UpdateConditionSetItemRequestBody

__all__ = ["ConditionSetItemIntentPatchRequestDetails"]


class ConditionSetItemIntentPatchRequestDetails(BaseModel):
    """Request details for updating a single condition set item in place via intent."""

    body: UpdateConditionSetItemRequestBody
    """Fields to update on a condition set item; at least one is required."""

    method: Literal["PATCH"]

    url: str
