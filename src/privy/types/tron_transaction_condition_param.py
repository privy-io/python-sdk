# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from .condition_operator import ConditionOperator
from .condition_value_param import ConditionValueParam
from .tron_transaction_condition_field_param import TronTransactionConditionFieldParam

__all__ = ["TronTransactionConditionParam"]


class TronTransactionConditionParam(TypedDict, total=False):
    """Policy condition evaluated against decoded TRON transaction fields."""

    field: Required[TronTransactionConditionFieldParam]
    """
    Supported TRON transaction field paths for policy conditions, in
    "TransactionType.field_name" format.
    """

    field_source: Required[Literal["tron_transaction"]]

    operator: Required[ConditionOperator]
    """Operator to use for policy conditions."""

    value: Required[ConditionValueParam]
    """Value to compare against in a policy condition.

    Can be a single string or an array of strings.
    """
