# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import json
from enum import Enum
from typing_extensions import Self


class ApplicationVersionState(str, Enum):
    """
    ApplicationVersionState
    """

    """
    allowed enum values
    """
    Pending = 'Pending'
    Successful = 'Successful'
    Failed = 'Failed'
    Superseded = 'Superseded'
    Replaced = 'Replaced'
    Unavailable = 'Unavailable'
    Canceled = 'Canceled'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of ApplicationVersionState from a JSON string"""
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
    [member._value_ for member in ApplicationVersionState],
    [
        "Pending",
        "Successful",
        "Failed",
        "Superseded",
        "Replaced",
        "Unavailable",
        "Canceled",
    ],
))
_DESCRIPTIONS: dict[str, str] = dict(zip(
    [member._value_ for member in ApplicationVersionState],
    [
        "The version was applied and is still deploying; it cannot be rolled back to yet.",
        "The version deployed and can be rolled back to.",
        "The version did not deploy.",
        "The version deployed and a newer one has replaced it.",
        "A newer version replaced it before it finished deploying; it cannot be rolled back to.",
        "The version is kept in history, but what it deployed can no longer be verified, so it cannot be rolled back to.",
        "The version's run was canceled before it finished.",
    ],
))

