# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["TmmfOrderFee"]


class TmmfOrderFee(BaseModel):
    """
    The provider's fees for a tMMF order, in the currency it settles in: the deposit asset for a deposit, the withdraw asset for a withdrawal.
    """

    amount: str
    """A non-negative decimal amount in the asset's standard unit, e.g. "0.50"."""
