# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import json
from enum import Enum
from typing_extensions import Self


class ClusterInfrastructureUnpriced(str, Enum):
    """
    ClusterInfrastructureUnpriced
    """

    """
    allowed enum values
    """
    NotMetered = 'NotMetered'
    NoPriceSource = 'NoPriceSource'
    SharedWithServices = 'SharedWithServices'
    NotCounted = 'NotCounted'
    NoSheetRate = 'NoSheetRate'
    SupportUnknown = 'SupportUnknown'
    BilledByWorkload = 'BilledByWorkload'
    NotReported = 'NotReported'
    OtherCurrency = 'OtherCurrency'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ClusterInfrastructureUnpriced from a JSON string"""
        return cls(json.loads(json_str))

    @classmethod
    def _missing_(cls, value: object) -> Self | None:
        """Accept a value this version does not know, keeping it as given.

        The API may add values to this enum at any time. One this version does
        not list parses to a member whose ``value`` is the string received, so
        it is never lost and is sent back unchanged; it equals no listed member.
        """
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member

    @property
    def label(self) -> str | None:
        """The display name the API document gives this value.

        ``None`` for a value this version of the package does not list.
        """
        return _LABELS.get(self._value_)

    @property
    def description(self) -> str | None:
        """What this value means, as the API document describes it.

        ``None`` for a value this version of the package does not list.
        """
        return _DESCRIPTIONS.get(self._value_)

    @classmethod
    def label_for(cls, value: str) -> str | None:
        """The display name of a value, or ``None`` for one this version does not list."""
        return _LABELS.get(value)

    @classmethod
    def description_for(cls, value: str) -> str | None:
        """What a value means, or ``None`` for one this version does not list."""
        return _DESCRIPTIONS.get(value)



# The API document lists the labels and descriptions in the order of the values,
# which is also the order of the members above.
_LABELS: dict[str, str] = dict(zip(
    [member._value_ for member in ClusterInfrastructureUnpriced],
    [
        "Not metered",
        "No published price",
        "Priced with services",
        "Not counted",
        "No rate in your price sheet",
        "Support not checked",
        "Billed by workload",
        "Not reported",
        "Different currency",
    ],
))
_DESCRIPTIONS: dict[str, str] = dict(zip(
    [member._value_ for member in ClusterInfrastructureUnpriced],
    [
        "It is billed by volume, which AstroPulse does not measure.",
        "AstroPulse holds no published price for it in this region.",
        "Its charge is shared with the cluster's LoadBalancer Services and counted with them.",
        "How many the cluster gets depends on its network, so no total is given.",
        "Your price sheet has no rate for it, so it is not priced.",
        "Whether this Kubernetes version is in extended support, which costs more, could not be checked.",
        "It is billed for what your workloads use, so it is not in this estimate.",
        "How much of it the cluster has is not known here, so it is not priced.",
        "Its price is in a different currency from the total.",
    ],
))

