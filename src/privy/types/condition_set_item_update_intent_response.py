# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .condition_set import ConditionSet
from .base_action_result import BaseActionResult
from .condition_set_item import ConditionSetItem
from .base_intent_response import BaseIntentResponse
from .condition_set_item_intent_patch_request_details import ConditionSetItemIntentPatchRequestDetails

__all__ = ["ConditionSetItemUpdateIntentResponse"]


class ConditionSetItemUpdateIntentResponse(BaseIntentResponse):
    """Response for an intent that updates a single condition set item in place"""

    intent_type: Literal["CONDITION_SET_ITEM"]

    request_details: ConditionSetItemIntentPatchRequestDetails
    """Request details for updating a single condition set item in place via intent."""

    action_result: Optional[BaseActionResult] = None
    """
    Result of condition set item execution (only present if status is 'executed' or
    'failed')
    """

    condition_set: Optional[ConditionSet] = None
    """A condition set for grouping related condition values."""

    current_resource_data: Optional[ConditionSetItem] = None
    """A single item in a condition set."""
