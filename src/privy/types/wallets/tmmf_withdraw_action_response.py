# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from ..._models import BaseModel
from .failure_reason import FailureReason
from .tmmf_order_fee import TmmfOrderFee
from .tmmf_order_type import TmmfOrderType
from .wallet_action_step import WalletActionStep
from .wallet_action_status import WalletActionStatus
from .wisdom_tree_settlement_fund_amount import WisdomTreeSettlementFundAmount
from .wisdom_tree_settlement_withdraw_asset_amount import WisdomTreeSettlementWithdrawAssetAmount

__all__ = ["TmmfWithdrawActionResponse"]


class TmmfWithdrawActionResponse(BaseModel):
    """A tokenized money market fund (tMMF) withdrawal."""

    id: str
    """The ID of the wallet action."""

    created_at: datetime
    """ISO 8601 timestamp of when the wallet action was created."""

    expected_settlement_date: Optional[str] = None
    """When the provider expects the order to settle, as an ISO 8601 date-time (e.g.

    `2026-11-05T21:00:00Z`), or null until it reports one.
    """

    fee: Optional[TmmfOrderFee] = None
    """
    The provider's fees for a tMMF order, in the currency it settles in: the deposit
    asset for a deposit, the withdraw asset for a withdrawal.
    """

    nav_usd: Optional[str] = None
    """
    NAV per share in USD the provider reports for the order, as a decimal string
    (e.g. `1.0005`), or null until it reports one.
    """

    order_type: TmmfOrderType
    """
    How a tMMF order fills: `secondary` from the provider pool in minutes, or
    `primary` at the next NAV strike.
    """

    received: Optional[WisdomTreeSettlementWithdrawAssetAmount] = None
    """An amount of the currency a tMMF withdrawal receives."""

    requested: WisdomTreeSettlementFundAmount
    """An amount of fund shares a tMMF order sends or receives."""

    status: WalletActionStatus
    """Status of a wallet action."""

    type: Literal["tmmf_withdraw"]

    wallet_id: str
    """The ID of the wallet involved in the action."""

    failure_reason: Optional[FailureReason] = None
    """A description of why a wallet action (or a step within a wallet action) failed."""

    reference_id: Optional[str] = None
    """Developer-provided reference ID, if one was included in the request."""

    steps: Optional[List[WalletActionStep]] = None
    """The steps of the wallet action. Only returned if `?include=steps` is provided."""
