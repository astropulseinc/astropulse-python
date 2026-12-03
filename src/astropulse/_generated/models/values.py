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
from astropulse._generated.models.helm_value_type import HelmValueType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class Values(BaseModel):
    """
    Values
    """ # noqa: E501
    files: Optional[List[StrictStr]] = Field(default=None, description="files are the values files, used when `type` is `Files`; for a `Repository` source they are relative to `path`.")
    object: Optional[Dict[str, Any]] = Field(default=None, description="object is the values written inline, used when `type` is `Object`. They are kept in the version history as written, so pass a secret by reference to a Kubernetes Secret the chart reads.")
    type: Optional[HelmValueType] = Field(default=None, description="type is where the values are written: `Files` or `Object`.")
    __properties: ClassVar[List[str]] = ["files", "object", "type"]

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
        """Create an instance of Values from a JSON string"""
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
        """Create an instance of Values from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "files": obj.get("files"),
            "object": obj.get("object"),
            "type": obj.get("type")
        })
        return _obj


