# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from .._models import BaseModel
from .condition_value import ConditionValue
from .condition_operator import ConditionOperator
from .tron_transaction_condition_field import TronTransactionConditionField

__all__ = ["TronTransactionCondition"]


class TronTransactionCondition(BaseModel):
    """Policy condition evaluated against decoded TRON transaction fields."""

    field: TronTransactionConditionField
    """
    Supported TRON transaction field paths for policy conditions, in
    "TransactionType.field_name" format.
    """

    field_source: Literal["tron_transaction"]

    operator: ConditionOperator
    """Operator to use for policy conditions."""

    value: ConditionValue
    """Value to compare against in a policy condition.

    Can be a single string or an array of strings.
    """
