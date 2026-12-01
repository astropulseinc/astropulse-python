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
from astropulse._generated.models.application_source import ApplicationSource
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ApplicationSourceStarter(BaseModel):
    """
    ApplicationSourceStarter
    """ # noqa: E501
    description: Optional[StrictStr] = Field(default=None, description="description says in one line what the starter runs.")
    label: Optional[StrictStr] = Field(default=None, description="label is the starter's name for people.")
    name: Optional[StrictStr] = Field(default=None, description="name identifies the starter, such as `oumi`.")
    source: Optional[ApplicationSource] = Field(default=None, description="source is the starter's source, in the shape `source` takes: apply it as it stands, or change it first.")
    workspace_use: Optional[StrictStr] = Field(default=None, description="workspaceUse says in one line where the starter's code reads its inputs and writes its checkpoints and output; absent for a source with no run workspace.", alias="workspaceUse")
    __properties: ClassVar[List[str]] = ["description", "label", "name", "source", "workspaceUse"]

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
        """Create an instance of ApplicationSourceStarter from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of source
        if self.source:
            _dict['source'] = self.source.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ApplicationSourceStarter from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "description": obj.get("description"),
            "label": obj.get("label"),
            "name": obj.get("name"),
            "source": ApplicationSource.from_dict(obj["source"]) if obj.get("source") is not None else None,
            "workspaceUse": obj.get("workspaceUse")
        })
        return _obj


