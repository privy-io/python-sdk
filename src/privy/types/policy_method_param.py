# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypeAlias

__all__ = ["PolicyMethodParam"]

PolicyMethodParam: TypeAlias = Union[
    Literal[
        "eth_sendTransaction",
        "eth_signTransaction",
        "eth_signUserOperation",
        "eth_signTypedData_v4",
        "personal_sign",
        "eth_sign7702Authorization",
        "wallet_sendCalls",
        "secp256k1_sign",
        "signTransaction",
        "signAndSendTransaction",
        "signMessage",
        "exportPrivateKey",
        "exportSeedPhrase",
        "signTransactionBytes",
        "signRawMessageBytes",
        "tron_sendTransaction",
        "tron_signTransaction",
        "xrpl_signTransaction",
        "earn_deposit",
        "earn_withdraw",
        "earn_incentive_claim",
        "transfer",
        "*",
    ],
    str,
]
