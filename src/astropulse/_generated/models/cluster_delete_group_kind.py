# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import json
from enum import Enum
from typing_extensions import Self


class ClusterDeleteGroupKind(str, Enum):
    """
    ClusterDeleteGroupKind
    """

    """
    allowed enum values
    """
    Applications = 'Applications'
    Addons = 'Addons'
    Volumes = 'Volumes'
    CloudResources = 'CloudResources'
    AccessPolicies = 'AccessPolicies'
    Profiles = 'Profiles'
    Records = 'Records'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ClusterDeleteGroupKind from a JSON string"""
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
    [member._value_ for member in ClusterDeleteGroupKind],
    [
        "Applications",
        "Add-ons",
        "Volumes",
        "Cloud resources",
        "Access policies",
        "Application profiles",
        "AstroPulse records",
    ],
))
_DESCRIPTIONS: dict[str, str] = dict(zip(
    [member._value_ for member in ClusterDeleteGroupKind],
    [
        "The cluster's applications.",
        "The cluster's add-ons.",
        "The cluster's volumes.",
        "The cluster's other resources in your cloud account, such as its network and load balancers.",
        "The organization's access policies the cluster's applications use.",
        "The application profiles that place applications on the cluster.",
        "What AstroPulse keeps for the cluster, such as its cost history and stored credentials.",
    ],
))

