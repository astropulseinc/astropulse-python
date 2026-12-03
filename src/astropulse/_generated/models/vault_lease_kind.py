# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import json
from enum import Enum
from typing_extensions import Self


class VaultLeaseKind(str, Enum):
    """
    VaultLeaseKind
    """

    """
    allowed enum values
    """
    Huggingface = 'huggingface'
    Wandb = 'wandb'
    Mlflow = 'mlflow'
    ModelProvider = 'model-provider'
    Slack = 'slack'
    AccessPolicyKeys = 'access-policy-keys'
    SelfhostedAws = 'selfhosted-aws'
    SelfhostedGcp = 'selfhosted-gcp'
    ManagedAws = 'managed-aws'
    ManagedGcp = 'managed-gcp'
    ManagedAzure = 'managed-azure'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of VaultLeaseKind from a JSON string"""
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
    [member._value_ for member in VaultLeaseKind],
    [
        "Hugging Face token",
        "Weights & Biases API key",
        "MLflow tracking server",
        "Model provider API key",
        "Slack connection",
        "Access policy API keys",
        "Self-hosted AWS credentials",
        "Self-hosted Google Cloud credentials",
        "Amazon EKS credentials",
        "GKE credentials",
        "AKS credentials",
    ],
))
_DESCRIPTIONS: dict[str, str] = dict(zip(
    [member._value_ for member in VaultLeaseKind],
    [
        "Downloads gated models from Hugging Face on every cluster.",
        "Runs report to Weights & Biases.",
        "Runs report to an MLflow tracking server.",
        "Calls a hosted model provider.",
        "Delivers notifications to Slack.",
        "The keys that call the model endpoints an access policy protects.",
        "Create, change and repair a self-hosted cluster on AWS.",
        "Create, change and repair a self-hosted cluster on Google Cloud.",
        "The AWS credentials an EKS cluster was created with.",
        "The Google Cloud credentials a GKE cluster was created with.",
        "The Azure credentials an AKS cluster was created with.",
    ],
))

