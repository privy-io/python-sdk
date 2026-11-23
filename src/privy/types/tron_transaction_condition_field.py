# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Literal, TypeAlias

__all__ = ["TronTransactionConditionField"]

TronTransactionConditionField: TypeAlias = Union[
    Literal[
        "TransferContract.to_address",
        "TransferContract.amount",
        "TriggerSmartContract.contract_address",
        "TriggerSmartContract.call_value",
        "TriggerSmartContract.token_id",
        "TriggerSmartContract.call_token_value",
        "DelegateResourceContract.receiver_address",
        "DelegateResourceContract.balance",
        "DelegateResourceContract.resource",
        "UnDelegateResourceContract.receiver_address",
        "UnDelegateResourceContract.balance",
        "UnDelegateResourceContract.resource",
    ],
    str,
]
