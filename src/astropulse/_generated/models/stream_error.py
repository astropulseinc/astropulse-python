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
from astropulse._generated.models.error_reason import ErrorReason
from astropulse._generated.models.notice_severity import NoticeSeverity
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class StreamError(BaseModel):
    """
    StreamError
    """ # noqa: E501
    code: Optional[ErrorReason] = Field(default=None, description="What went wrong, or for a notice, what it is about.")
    message: Optional[StrictStr] = Field(default=None, description="What happened, in words for a person to read.")
    reason: Optional[ErrorReason] = Field(default=None, description="The cause of the error, such as ClusterUnreachable when the cluster could not be reached. Empty when no cause is known.")
    severity: Optional[NoticeSeverity] = Field(default=None, description="How much the notice matters; absent when the message carries none.")
    __properties: ClassVar[List[str]] = ["code", "message", "reason", "severity"]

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
        """Create an instance of StreamError from a JSON string"""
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
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of StreamError from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "code": obj.get("code"),
            "message": obj.get("message"),
            "reason": obj.get("reason"),
            "severity": obj.get("severity")
        })
        return _obj


