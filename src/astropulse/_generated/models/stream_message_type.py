# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import json
from enum import Enum
from typing_extensions import Self


class StreamMessageType(str, Enum):
    """
    StreamMessageType
    """

    """
    allowed enum values
    """
    Connected = 'connected'
    Error = 'error'
    ProgressEvent = 'progress_event'
    LogEntry = 'log_entry'
    Log = 'log'
    Event = 'event'
    Condition = 'condition'
    EventsComplete = 'events_complete'
    StatusUpdate = 'status_update'
    InitialStatus = 'initial_status'
    PodList = 'pod_list'
    ContainerList = 'container_list'
    Notice = 'notice'
    LogSummary = 'log_summary'
    Complete = 'complete'
    ClientReady = 'clientReady'

    @classmethod
    def from_json(cls, json_str: str) -> Self:
        """Create an instance of StreamMessageType from a JSON string"""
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
    [member._value_ for member in StreamMessageType],
    [
        "Connected",
        "Error",
        "Progress event",
        "Log entry",
        "Log",
        "Event",
        "Condition",
        "Events complete",
        "Status update",
        "Initial status",
        "Pod list",
        "Container list",
        "Notice",
        "Log summary",
        "Complete",
        "Client ready",
    ],
))
_DESCRIPTIONS: dict[str, str] = dict(zip(
    [member._value_ for member in StreamMessageType],
    [
        "The stream is open; the data names what it follows.",
        "The stream failed; the error member carries the message, its code and its cause.",
        "One progress event of a cluster operation.",
        "One log line of a cluster operation.",
        "Log lines from one of the application's pods.",
        "One application or Kubernetes event.",
        "One of the application's conditions, such as a sync or health problem.",
        "Every event that existed when the stream opened has been sent.",
        "The status changed; the data is the new status.",
        "The current status, sent once before any update.",
        "The application's pods whose logs can be followed.",
        "The pod's containers, sent when it has several and none was named; the logs that follow are its default container's.",
        "The stream returns something other than what was asked for; the notice member says what it returns instead.",
        "Ends a windowed or filtered log read with what the window held and what was shown.",
        "The operation ended, and the stream ends with it.",
        "Sent by the client once it is ready to receive messages.",
    ],
))

