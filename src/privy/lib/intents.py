"""Public intent operations."""

# The generated resource uses flattened keyword arguments. This public layer
# intentionally follows the handwritten SDK convention of accepting generated
# request-body TypedDicts, so its overrides have a narrower ergonomic signature.
# pyright: reportIncompatibleMethodOverride=false, reportImplicitOverride=false
# mypy: disable-error-code="override"

from __future__ import annotations

from typing import Any, Callable, Optional, cast

import httpx

from .._types import Omit, Headers, NotGiven, omit, not_given
from .._client import PrivyAPI
from .request_url import build_request_url
from .jwt_exchange import JWTExchangeService
from .authorization import MutationMethod, prepare_request
from .request_expiry import RequestExpiryProvider, resolve_request_expiry
from .request_options import PrivyRequestOptions
from ..resources.intents import IntentsResource
from ..types.intent_rpc_params import IntentRpcParams
from ..types.rpc_intent_response import RpcIntentResponse
from ..types.intent_transfer_params import IntentTransferParams
from ..types.policy_intent_response import PolicyIntentResponse
from ..types.wallet_intent_response import WalletIntentResponse
from ..types.raw_sign_intent_response import RawSignIntentResponse
from ..types.transfer_intent_response import TransferIntentResponse
from ..types.key_quorum_intent_response import KeyQuorumIntentResponse
from ..types.intent_update_policy_params import IntentUpdatePolicyParams
from ..types.intent_update_wallet_params import IntentUpdateWalletParams
from ..types.raw_sign_input_params_param import RawSignInputParamsParam
from ..types.rule_delete_intent_response import RuleDeleteIntentResponse
from ..types.rule_mutate_intent_response import RuleMutateIntentResponse
from ..types.policy_delete_intent_response import PolicyDeleteIntentResponse
from ..types.intent_update_key_quorum_params import IntentUpdateKeyQuorumParams
from ..types.intent_create_policy_rule_params import IntentCreatePolicyRuleParams
from ..types.intent_update_policy_rule_params import IntentUpdatePolicyRuleParams
from ..types.key_quorum_delete_intent_response import KeyQuorumDeleteIntentResponse
from ..types.condition_set_delete_intent_response import ConditionSetDeleteIntentResponse
from ..types.condition_set_items_request_body_param import ConditionSetItemsRequestBodyParam
from ..types.condition_set_item_delete_intent_response import ConditionSetItemDeleteIntentResponse
from ..types.condition_set_item_mutate_intent_response import ConditionSetItemMutateIntentResponse
from ..types.condition_set_item_update_intent_response import ConditionSetItemUpdateIntentResponse

__all__ = ["PrivyIntentsService"]


class PrivyIntentsService(IntentsResource):
    """Intent operations with client-level request-expiry defaults."""

    def __init__(
        self,
        client: PrivyAPI,
        request_expiry_provider: RequestExpiryProvider | None = None,
        jwt_exchanger: JWTExchangeService | None = None,
    ) -> None:
        super().__init__(client)
        self._request_expiry_provider = request_expiry_provider
        self._jwt_exchanger = jwt_exchanger

    def _prepare_request(
        self,
        *,
        method: MutationMethod,
        path: str,
        body: dict[str, object],
        request_options: PrivyRequestOptions | None,
        preserve_empty_body: bool = False,
        privy_request_expiry: str | Omit = omit,
        signed_body: object | None = None,
    ) -> tuple[str | Omit, dict[str, str] | None]:
        # Overrides of flattened generated methods keep their privy_request_expiry keyword.
        if not isinstance(privy_request_expiry, Omit):
            body["privy_request_expiry"] = privy_request_expiry
        options = request_options or PrivyRequestOptions()
        raw_request_expiry = body.pop("privy_request_expiry", None)
        request_expiry = (
            options.request_expiry
            if options.request_expiry is not None
            else raw_request_expiry
            if raw_request_expiry is not None
            else resolve_request_expiry(None, self._request_expiry_provider)
        )
        prepared = prepare_request(
            app_id=self._client.app_id,
            method=method,
            url=build_request_url(self._client, path),
            body=body if signed_body is None else signed_body,
            authorization_context=options.authorization_context,
            request_expiry=cast(Any, request_expiry),
            jwt_exchanger=self._jwt_exchanger,
            preserve_empty_body=preserve_empty_body,
        )
        signature = prepared.headers.get("privy-authorization-signature")
        extra_headers = {"privy-authorization-signature": signature} if signature is not None else None
        expiry_header = str(request_expiry) if request_expiry is not None else omit
        return expiry_header, extra_headers

    def rpc(
        self,
        wallet_id: str,
        *,
        intent_rpc_request_body: IntentRpcParams,
        request_options: PrivyRequestOptions | None = None,
    ) -> RpcIntentResponse:
        body = dict(intent_rpc_request_body)
        expiry_header, extra_headers = self._prepare_request(
            method="POST",
            path=f"/v1/intents/wallets/{wallet_id}/rpc",
            body=body,
            request_options=request_options,
        )
        generated: Any = super()
        rpc = cast(Callable[..., RpcIntentResponse], generated.rpc)
        return rpc(
            wallet_id,
            **body,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def transfer(
        self,
        wallet_id: str,
        *,
        intent_transfer_params: IntentTransferParams,
        request_options: PrivyRequestOptions | None = None,
    ) -> TransferIntentResponse:
        body = dict(intent_transfer_params)
        expiry_header, extra_headers = self._prepare_request(
            method="POST",
            path=f"/v1/intents/wallets/{wallet_id}/transfer",
            body=body,
            request_options=request_options,
        )
        generated: Any = super()
        transfer = cast(Callable[..., TransferIntentResponse], generated.transfer)
        return transfer(
            wallet_id,
            **body,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def create_policy_rule(
        self,
        policy_id: str,
        *,
        intent_create_policy_rule_params: IntentCreatePolicyRuleParams,
        request_options: PrivyRequestOptions | None = None,
    ) -> RuleMutateIntentResponse:
        body = dict(intent_create_policy_rule_params)
        expiry_header, extra_headers = self._prepare_request(
            method="POST",
            path=f"/v1/intents/policies/{policy_id}/rules",
            body=body,
            request_options=request_options,
        )
        generated: Any = super()
        create_policy_rule = cast(Callable[..., RuleMutateIntentResponse], generated.create_policy_rule)
        return create_policy_rule(
            policy_id,
            **body,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def delete_policy_rule(
        self,
        rule_id: str,
        *,
        policy_id: str,
        request_options: PrivyRequestOptions | None = None,
    ) -> RuleDeleteIntentResponse:
        expiry_header, extra_headers = self._prepare_request(
            method="DELETE",
            path=f"/v1/intents/policies/{policy_id}/rules/{rule_id}",
            body={},
            request_options=request_options,
            preserve_empty_body=True,
        )
        generated: Any = super()
        delete_policy_rule = cast(Callable[..., RuleDeleteIntentResponse], generated.delete_policy_rule)
        return delete_policy_rule(
            rule_id,
            policy_id=policy_id,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def update_policy(
        self,
        policy_id: str,
        *,
        intent_update_policy_params: IntentUpdatePolicyParams,
        request_options: PrivyRequestOptions | None = None,
    ) -> PolicyIntentResponse:
        body = dict(intent_update_policy_params)
        expiry_header, extra_headers = self._prepare_request(
            method="PATCH",
            path=f"/v1/intents/policies/{policy_id}",
            body=body,
            request_options=request_options,
        )
        generated: Any = super()
        update_policy = cast(Callable[..., PolicyIntentResponse], generated.update_policy)
        return update_policy(
            policy_id,
            **body,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def update_policy_rule(
        self,
        rule_id: str,
        *,
        intent_update_policy_rule_params: IntentUpdatePolicyRuleParams,
        request_options: PrivyRequestOptions | None = None,
    ) -> RuleMutateIntentResponse:
        body = dict(intent_update_policy_rule_params)
        policy_id = cast(str, body.pop("policy_id"))
        expiry_header, extra_headers = self._prepare_request(
            method="PATCH",
            path=f"/v1/intents/policies/{policy_id}/rules/{rule_id}",
            body=body,
            request_options=request_options,
        )
        generated: Any = super()
        update_policy_rule = cast(Callable[..., RuleMutateIntentResponse], generated.update_policy_rule)
        return update_policy_rule(
            rule_id,
            policy_id=policy_id,
            **body,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def update_wallet(
        self,
        wallet_id: str,
        *,
        intent_update_wallet_params: IntentUpdateWalletParams,
        request_options: PrivyRequestOptions | None = None,
    ) -> WalletIntentResponse:
        body = dict(intent_update_wallet_params)
        expiry_header, extra_headers = self._prepare_request(
            method="PATCH",
            path=f"/v1/intents/wallets/{wallet_id}",
            body=body,
            request_options=request_options,
        )
        generated: Any = super()
        update_wallet = cast(Callable[..., WalletIntentResponse], generated.update_wallet)
        return update_wallet(
            wallet_id,
            **body,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def update_key_quorum(
        self,
        key_quorum_id: str,
        *,
        intent_update_key_quorum_params: IntentUpdateKeyQuorumParams,
        request_options: PrivyRequestOptions | None = None,
    ) -> KeyQuorumIntentResponse:
        body = dict(intent_update_key_quorum_params)
        expiry_header, extra_headers = self._prepare_request(
            method="PATCH",
            path=f"/v1/intents/key_quorums/{key_quorum_id}",
            body=body,
            request_options=request_options,
        )
        generated: Any = super()
        update_key_quorum = cast(Callable[..., KeyQuorumIntentResponse], generated.update_key_quorum)
        return update_key_quorum(
            key_quorum_id,
            **body,
            privy_request_expiry=expiry_header,
            extra_headers=extra_headers,
        )

    def raw_sign(
        self,
        wallet_id: str,
        *,
        params: RawSignInputParamsParam,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RawSignIntentResponse:
        expiry_header, signature_headers = self._prepare_request(
            method="POST",
            path=f"/v1/intents/wallets/{wallet_id}/raw_sign",
            body={"params": params},
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
        )
        return super().raw_sign(
            wallet_id,
            params=params,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )

    def create_condition_set_items(
        self,
        condition_set_id: str,
        *,
        condition_set_items_request_body: ConditionSetItemsRequestBodyParam,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConditionSetItemMutateIntentResponse:
        expiry_header, signature_headers = self._prepare_request(
            method="POST",
            path=f"/v1/intents/condition_sets/{condition_set_id}/condition_set_items",
            body={},
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
            signed_body=condition_set_items_request_body,
        )
        return super().create_condition_set_items(
            condition_set_id,
            condition_set_items_request_body=condition_set_items_request_body,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )

    def update_condition_set_items(
        self,
        condition_set_id: str,
        *,
        condition_set_items_request_body: ConditionSetItemsRequestBodyParam,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConditionSetItemMutateIntentResponse:
        expiry_header, signature_headers = self._prepare_request(
            method="PUT",
            path=f"/v1/intents/condition_sets/{condition_set_id}/condition_set_items",
            body={},
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
            signed_body=condition_set_items_request_body,
        )
        return super().update_condition_set_items(
            condition_set_id,
            condition_set_items_request_body=condition_set_items_request_body,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )

    def update_condition_set_item(
        self,
        condition_set_item_id: str,
        *,
        condition_set_id: str,
        name: Optional[str] | Omit = omit,
        value: str | Omit = omit,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConditionSetItemUpdateIntentResponse:
        # `name=None` is meaningful (it clears the label), so only omitted fields are dropped.
        body: dict[str, object] = {
            key: field for key, field in (("name", name), ("value", value)) if not isinstance(field, Omit)
        }
        expiry_header, signature_headers = self._prepare_request(
            method="PATCH",
            path=f"/v1/intents/condition_sets/{condition_set_id}/condition_set_items/{condition_set_item_id}",
            body=body,
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
        )
        return super().update_condition_set_item(
            condition_set_item_id,
            condition_set_id=condition_set_id,
            name=name,
            value=value,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )

    def delete_condition_set(
        self,
        condition_set_id: str,
        *,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConditionSetDeleteIntentResponse:
        expiry_header, signature_headers = self._prepare_request(
            method="DELETE",
            path=f"/v1/intents/condition_sets/{condition_set_id}",
            body={},
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
        )
        return super().delete_condition_set(
            condition_set_id,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )

    def delete_condition_set_item(
        self,
        condition_set_item_id: str,
        *,
        condition_set_id: str,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConditionSetItemDeleteIntentResponse:
        expiry_header, signature_headers = self._prepare_request(
            method="DELETE",
            path=f"/v1/intents/condition_sets/{condition_set_id}/condition_set_items/{condition_set_item_id}",
            body={},
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
        )
        return super().delete_condition_set_item(
            condition_set_item_id,
            condition_set_id=condition_set_id,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )

    def delete_policy(
        self,
        policy_id: str,
        *,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PolicyDeleteIntentResponse:
        expiry_header, signature_headers = self._prepare_request(
            method="DELETE",
            path=f"/v1/intents/policies/{policy_id}",
            body={},
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
        )
        return super().delete_policy(
            policy_id,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )

    def delete_key_quorum(
        self,
        key_quorum_id: str,
        *,
        privy_request_expiry: str | Omit = omit,
        request_options: PrivyRequestOptions | None = None,
        extra_headers: Headers | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> KeyQuorumDeleteIntentResponse:
        expiry_header, signature_headers = self._prepare_request(
            method="DELETE",
            path=f"/v1/intents/key_quorums/{key_quorum_id}",
            body={},
            request_options=request_options,
            privy_request_expiry=privy_request_expiry,
        )
        return super().delete_key_quorum(
            key_quorum_id,
            privy_request_expiry=expiry_header,
            extra_headers=_merge_headers(signature_headers, extra_headers),
            timeout=timeout,
        )


def _merge_headers(signature_headers: dict[str, str] | None, extra_headers: Headers | None) -> Headers | None:
    if signature_headers is None:
        return extra_headers
    return {**signature_headers, **(extra_headers or {})}
