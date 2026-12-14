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
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelTrainingAddonPackages(BaseModel):
    """
    ModelTrainingAddonPackages
    """ # noqa: E501
    file_hosts: Optional[List[StrictStr]] = Field(default=None, description="fileHosts are the hosts the package index serves package files from, when they are not the index's own host, such as `files.example.com`. Each is written like an `egress.hosts` entry and is set only together with `indexUrl`.", alias="fileHosts")
    index_url: Optional[StrictStr] = Field(default=None, description="indexUrl is the Python package index a run's nodes install from, such as `https://pypi.example.com/simple`, an `https://` URL with no credentials in it. Left out, the add-on's default index.", alias="indexUrl", json_schema_extra={"examples": ["https://pypi.example.com/simple"]})
    __properties: ClassVar[List[str]] = ["fileHosts", "indexUrl"]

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
        """Create an instance of ModelTrainingAddonPackages from a JSON string"""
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
        """Create an instance of ModelTrainingAddonPackages from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "fileHosts": obj.get("fileHosts"),
            "indexUrl": obj.get("indexUrl")
        })
        return _obj


