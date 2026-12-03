# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ScanFindingsSeverityCounts(BaseModel):
    """
    ScanFindingsSeverityCounts
    """ # noqa: E501
    critical: Optional[StrictInt] = Field(default=None, description="critical is how many vulnerabilities are rated critical.")
    high: Optional[StrictInt] = Field(default=None, description="high is how many vulnerabilities are rated high.")
    low: Optional[StrictInt] = Field(default=None, description="low is how many vulnerabilities are rated low.")
    medium: Optional[StrictInt] = Field(default=None, description="medium is how many vulnerabilities are rated medium.")
    var_none: Optional[StrictInt] = Field(default=None, description="none is how many findings are informational only, with no severity assigned.", alias="none")
    unknown: Optional[StrictInt] = Field(default=None, description="unknown is how many vulnerabilities have no severity rating.")
    __properties: ClassVar[List[str]] = ["critical", "high", "low", "medium", "none", "unknown"]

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
        """Create an instance of ScanFindingsSeverityCounts from a JSON string"""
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
        """Create an instance of ScanFindingsSeverityCounts from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "critical": obj.get("critical"),
            "high": obj.get("high"),
            "low": obj.get("low"),
            "medium": obj.get("medium"),
            "none": obj.get("none"),
            "unknown": obj.get("unknown")
        })
        return _obj


