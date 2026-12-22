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
from astropulse._generated.models.managed_addon_conflict_resolution import ManagedAddonConflictResolution
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class UpgradePlanManagedAddon(BaseModel):
    """
    UpgradePlanManagedAddon
    """ # noqa: E501
    conflict_resolution: Optional[ManagedAddonConflictResolution] = Field(default=None, description="conflictResolution is how the update treats a setting you changed on the add-on.", alias="conflictResolution")
    effect: Optional[StrictStr] = Field(default=None, description="effect is what the update does to the running cluster.")
    from_version: Optional[StrictStr] = Field(default=None, description="fromVersion is the version it runs now.", alias="fromVersion")
    name: Optional[StrictStr] = Field(default=None, description="name is the add-on's name.")
    to_version: Optional[StrictStr] = Field(default=None, description="toVersion is the version it moves to; the same as `fromVersion` when the update changes only its configuration.", alias="toVersion")
    __properties: ClassVar[List[str]] = ["conflictResolution", "effect", "fromVersion", "name", "toVersion"]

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
        """Create an instance of UpgradePlanManagedAddon from a JSON string"""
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
        """Create an instance of UpgradePlanManagedAddon from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "conflictResolution": obj.get("conflictResolution"),
            "effect": obj.get("effect"),
            "fromVersion": obj.get("fromVersion"),
            "name": obj.get("name"),
            "toVersion": obj.get("toVersion")
        })
        return _obj


