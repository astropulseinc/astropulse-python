# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import json
from enum import Enum
from typing_extensions import Self


class TrainingRecipeDatasetFormat(str, Enum):
    """
    TrainingRecipeDatasetFormat
    """

    """
    allowed enum values
    """
    MessagesJSONL = 'MessagesJSONL'
    MessagesParquet = 'MessagesParquet'
    PreferenceJSONL = 'PreferenceJSONL'
    PreferenceParquet = 'PreferenceParquet'
    TextJSONL = 'TextJSONL'
    TextParquet = 'TextParquet'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of TrainingRecipeDatasetFormat from a JSON string"""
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
    [member._value_ for member in TrainingRecipeDatasetFormat],
    [
        "Chat messages (JSON Lines)",
        "Chat messages (Parquet)",
        "Preference pairs (JSON Lines)",
        "Preference pairs (Parquet)",
        "Raw text (JSON Lines)",
        "Raw text (Parquet)",
    ],
))
_DESCRIPTIONS: dict[str, str] = dict(zip(
    [member._value_ for member in TrainingRecipeDatasetFormat],
    [
        "JSON Lines files of chat conversations, each line a `messages` list of `role` and `content`.",
        "Parquet files of chat conversations, as Hugging Face datasets publish them, each row a `messages` list of `role` and `content`.",
        "JSON Lines files of preference pairs, each line a `chosen` and a `rejected` answer to one prompt, given in a `prompt` column or as the start the two answers share; the prompt and answers are all text or all chat messages.",
        "Parquet files of preference pairs, as Hugging Face datasets publish them, each row a `chosen` and a `rejected` answer to one prompt, given in a `prompt` column or as the start the two answers share; the prompt and answers are all text or all chat messages.",
        "JSON Lines files of raw text, one document per line in a `text` field.",
        "Parquet files of raw text, as Hugging Face datasets publish them, one document per row in a `text` column.",
    ],
))

