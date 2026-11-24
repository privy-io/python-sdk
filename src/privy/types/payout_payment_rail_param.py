# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypeAlias

__all__ = ["PayoutPaymentRailParam"]

PayoutPaymentRailParam: TypeAlias = Union[
    Literal["ach", "ach_same_day", "wire", "fednow", "sepa", "faster_payments", "pix", "spei"], str
]
