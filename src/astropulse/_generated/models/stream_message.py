# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.stream_error import StreamError
from astropulse._generated.models.stream_message_type import StreamMessageType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class StreamMessage(BaseModel):
    """
    StreamMessage
    """ # noqa: E501
    data: Optional[Any] = Field(default=None, description="The message's content, whose shape depends on the type.")
    error: Optional[StreamError] = Field(default=None, description="The error, on a message whose type is error; data carries the same.")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="The envelope's version and the message's request ID. An application status stream adds status, statusTone, displayStatus, statusReason, statusNotice, notices and run, each the application's own field of that name, and notServing, why a running application does not serve; it sends no currentOperation.")
    notice: Optional[StreamError] = Field(default=None, description="The notice, on a message whose type is notice; data carries the same.")
    timestamp: Optional[StrictStr] = Field(default=None, description="When the server sent the message, in UTC.")
    type: Optional[StreamMessageType] = Field(default=None, description="What the message is; it says what the data holds.")
    __properties: ClassVar[List[str]] = ["data", "error", "metadata", "notice", "timestamp", "type"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        return json.dumps(to_jsonable_python(self.to_dict()))

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        """Create an instance of StreamMessage from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        """
        excluded_fields: Set[str] = set([
        ])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        # override the default output from pydantic by calling `to_dict()` of error
        if self.error:
            _dict['error'] = self.error.to_dict()
        # override the default output from pydantic by calling `to_dict()` of notice
        if self.notice:
            _dict['notice'] = self.notice.to_dict()
        # set to None if data (nullable) is None
        # and model_fields_set contains the field
        if self.data is None and "data" in self.model_fields_set:
            _dict['data'] = None

        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of StreamMessage from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "data": obj.get("data"),
            "error": StreamError.from_dict(obj["error"]) if obj.get("error") is not None else None,
            "metadata": obj.get("metadata"),
            "notice": StreamError.from_dict(obj["notice"]) if obj.get("notice") is not None else None,
            "timestamp": obj.get("timestamp"),
            "type": obj.get("type")
        })
        return _obj


