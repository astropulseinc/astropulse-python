# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class RunRestart(BaseModel):
    """
    RunRestart
    """ # noqa: E501
    continued_from_percent: Optional[StrictInt] = Field(default=None, description="continuedFromPercent is the first percent done above 0 the run's code reported after the restart, where it went on from; absent until the cluster reports it.", alias="continuedFromPercent")
    continued_from_step: Optional[StrictInt] = Field(default=None, description="continuedFromStep is the step of the checkpoint the run went on from; absent until the code reports it came at least that far, for a run that starts from its first step again, and when it is not known.", alias="continuedFromStep")
    message: Optional[StrictStr] = Field(default=None, description="message is the restart in words, written by the platform: how far the run had come either side, then why the attempt before it ended and whether that counts toward `maxRestarts`, such as `Restarted at 42%; continued from 40%. The cluster took a node of the run away, which does not count toward maxRestarts.` after a node was taken away.")
    restarted_at_percent: Optional[StrictInt] = Field(default=None, description="restartedAtPercent is the last percent done the run's code reported before the restart; absent when it reported none.", alias="restartedAtPercent")
    restarted_at_step: Optional[StrictInt] = Field(default=None, description="restartedAtStep is the last training step known before the restart, the checkpoint saved at or after the last percent the code reported; absent when no such checkpoint, or not how many steps the run trains for, is known.", alias="restartedAtStep")
    started_at: Optional[datetime] = Field(default=None, description="startedAt is when the restarted run's nodes had all started, the attempt's own start; the run's first admission is `admittedAt`.", alias="startedAt")
    __properties: ClassVar[List[str]] = ["continuedFromPercent", "continuedFromStep", "message", "restartedAtPercent", "restartedAtStep", "startedAt"]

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
        """Create an instance of RunRestart from a JSON string"""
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
        """Create an instance of RunRestart from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "continuedFromPercent": obj.get("continuedFromPercent"),
            "continuedFromStep": obj.get("continuedFromStep"),
            "message": obj.get("message"),
            "restartedAtPercent": obj.get("restartedAtPercent"),
            "restartedAtStep": obj.get("restartedAtStep"),
            "startedAt": obj.get("startedAt")
        })
        return _obj


