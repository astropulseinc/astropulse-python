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

class ModelTrainingAddonEgress(BaseModel):
    """
    ModelTrainingAddonEgress
    """ # noqa: E501
    cidrs: Optional[List[StrictStr]] = Field(default=None, description="cidrs are the address ranges a run reaches directly on every TCP and UDP port but 3129, such as `10.0.0.0/16`. Together they cannot hold every IPv4 or every IPv6 address.")
    hosts: Optional[List[StrictStr]] = Field(default=None, description="hosts are the host names a run reaches on any port, such as `huggingface.co`, or `*.hf.co` for every name under `hf.co`. A run whose inputs, code repository or tracker reach a host not listed here or in `cidrs`, where AstroPulse can tell, is refused on the field that names it. The package index's hosts and `output`'s bucket are reached without being listed.")
    __properties: ClassVar[List[str]] = ["cidrs", "hosts"]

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
        """Create an instance of ModelTrainingAddonEgress from a JSON string"""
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
        """Create an instance of ModelTrainingAddonEgress from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "cidrs": obj.get("cidrs"),
            "hosts": obj.get("hosts")
        })
        return _obj


