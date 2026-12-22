# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import json
from enum import Enum
from typing_extensions import Self


class RunConditionReason(str, Enum):
    """
    RunConditionReason
    """

    """
    allowed enum values
    """
    QuotaReserved = 'QuotaReserved'
    WaitingForQuota = 'WaitingForQuota'
    WaitingForCapacity = 'WaitingForCapacity'
    Preempted = 'Preempted'
    Initializing = 'Initializing'
    DownloadingInputs = 'DownloadingInputs'
    Running = 'Running'
    Restarting = 'Restarting'
    NotAdmitted = 'NotAdmitted'
    NotFinished = 'NotFinished'
    Ended = 'Ended'
    Completed = 'Completed'
    Failed = 'Failed'
    ImagePullFailed = 'ImagePullFailed'
    InputUnreadable = 'InputUnreadable'
    CodeUnreadable = 'CodeUnreadable'
    WaitingForCredentials = 'WaitingForCredentials'
    OutOfMemory = 'OutOfMemory'
    ExitedWithError = 'ExitedWithError'
    ContainerStartFailed = 'ContainerStartFailed'
    NotRetryable = 'NotRetryable'
    DeadlineExceeded = 'DeadlineExceeded'
    RuntimeNotSupported = 'RuntimeNotSupported'
    PodFailed = 'PodFailed'
    Publishing = 'Publishing'
    PublishFailed = 'PublishFailed'
    WorkspaceFull = 'WorkspaceFull'
    WorkspaceUnwritable = 'WorkspaceUnwritable'
    NoOutput = 'NoOutput'
    Pending = 'Pending'
    NotReported = 'NotReported'
    RunRemoved = 'RunRemoved'
    Canceled = 'Canceled'
    IntegrationDisconnected = 'IntegrationDisconnected'
    VersionFailed = 'VersionFailed'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of RunConditionReason from a JSON string"""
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
    [member._value_ for member in RunConditionReason],
    [
        "Quota reserved",
        "Waiting for quota",
        "Waiting for capacity",
        "Preempted",
        "Initializing",
        "Downloading inputs",
        "Running",
        "Restarting",
        "Not admitted",
        "Not finished",
        "Ended",
        "Completed",
        "Failed",
        "Image pull failed",
        "Input unreadable",
        "Code unreadable",
        "Waiting for credentials",
        "Out of memory",
        "Exited with error",
        "Container start failed",
        "Not retryable",
        "Deadline exceeded",
        "Runtime not supported",
        "Pod failed",
        "Publishing",
        "Publish failed",
        "Workspace full",
        "Workspace unwritable",
        "No output",
        "Pending",
        "Not reported",
        "Run removed",
        "Canceled",
        "Integration disconnected",
        "Version failed",
    ],
))
_DESCRIPTIONS: dict[str, str] = dict(zip(
    [member._value_ for member in RunConditionReason],
    [
        "The run holds its quota.",
        "The run waits in its queue for quota.",
        "The run holds its quota and waits for nodes to run on.",
        "Work of a higher priority took the run's quota; the run waits to run again.",
        "The run's nodes are starting.",
        "The run is copying its base model, dataset or code onto its workspace before its nodes start.",
        "The run's code is running.",
        "The run's nodes are starting again after a failure.",
        "The run cannot start until it is admitted.",
        "The run has not ended.",
        "The run ended, so it no longer holds its quota or runs.",
        "The run's code finished.",
        "The run stopped without finishing.",
        "The cluster cannot pull the run's image.",
        "The run could not read its dataset or base model.",
        "The run could not check its code out of Git.",
        "A container of the run waits for one of its credentials to be placed on the cluster.",
        "A container of the run ran out of memory and was stopped.",
        "A container of the run exited with an error.",
        "A container of the run could not start, such as when its image lacks /bin/sh, which AstroPulse's node launcher runs under, or the program its command runs.",
        "The run's code exited with code 42, which asks not to be retried, so the run failed without restarting.",
        "The run's code ran for its whole maxDuration, or the run ran past its own time limit, and it was stopped.",
        "The cluster cannot run the run's training runtime.",
        "A pod of the run failed or was evicted, such as when its node ran low on memory or went away.",
        "The run's training finished, and its model is being published.",
        "The run could not write its model to its output folder, either when it checked its access before training or when it published the trained model.",
        "The workspace had too little free space for the run to start.",
        "The run could not create or write a folder of its own on its workspace.",
        "The training code finished and saved neither a model nor an adapter to its output folder.",
        "The cluster has not reported the run yet.",
        "The cluster does not report runs to AstroPulse, so the run's state is not known.",
        "The run was deleted from its cluster before it was seen to end.",
        "The run was canceled.",
        "The organization disconnected an integration the run read credentials from, so the run was stopped.",
        "The run's version failed with no report of the run from its cluster.",
    ],
))

