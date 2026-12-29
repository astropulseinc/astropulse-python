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
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ApplicationGitSourceStatus(BaseModel):
    """
    ApplicationGitSourceStatus
    """ # noqa: E501
    configured_ref: Optional[StrictStr] = Field(default=None, description="The branch, tag or commit the source names, as it was applied.", alias="configuredRef")
    git_commit_sha: Optional[StrictStr] = Field(default=None, description="The commit AstroPulse last deployed from the repository; absent until one was deployed, or when it could not be read.", alias="gitCommitSha")
    not_applied_commit: Optional[StrictStr] = Field(default=None, description="The branch's newer commit AstroPulse deployed on its own and that does not run yet: its last try did not go through, and AstroPulse tries it again by itself. Absent while paused, or when a later deploy replaced the try.", alias="notAppliedCommit")
    paused: Optional[StrictBool] = Field(default=None, description="Whether AstroPulse holds the application's automated sync because its organization may not read the repository now: new commits are not deployed until it may again, and the application keeps running what it last deployed.")
    paused_at: Optional[datetime] = Field(default=None, description="When the automated sync was paused; present only while paused, and when it is known.", alias="pausedAt")
    paused_reason: Optional[StrictStr] = Field(default=None, description="Why the automated sync is paused, in AstroPulse's words; present only while paused.", alias="pausedReason")
    __properties: ClassVar[List[str]] = ["configuredRef", "gitCommitSha", "notAppliedCommit", "paused", "pausedAt", "pausedReason"]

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
        """Create an instance of ApplicationGitSourceStatus from a JSON string"""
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
        """Create an instance of ApplicationGitSourceStatus from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "configuredRef": obj.get("configuredRef"),
            "gitCommitSha": obj.get("gitCommitSha"),
            "notAppliedCommit": obj.get("notAppliedCommit"),
            "paused": obj.get("paused"),
            "pausedAt": obj.get("pausedAt"),
            "pausedReason": obj.get("pausedReason")
        })
        return _obj


