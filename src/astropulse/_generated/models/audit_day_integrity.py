# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.audit_chain_finding import AuditChainFinding
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class AuditDayIntegrity(BaseModel):
    """
    AuditDayIntegrity
    """ # noqa: E501
    var_date: Optional[StrictStr] = Field(default=None, description="date is the UTC day, as YYYY-MM-DD.", alias="date")
    event_count: Optional[StrictInt] = Field(default=None, description="eventCount is how many events are stored for the day.", alias="eventCount")
    findings: Optional[List[AuditChainFinding]] = Field(default=None, description="findings are the events the check found wrong, in order; empty when each event links to the one before it.")
    last_hash: Optional[StrictStr] = Field(default=None, description="lastHash is the SHA-256 of the day's last stored event, as `sha256:` and the hex digest. For a day that has ended, a later check that reports a different hash shows that events were added to or removed from the end of the day.", alias="lastHash")
    __properties: ClassVar[List[str]] = ["date", "eventCount", "findings", "lastHash"]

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
        """Create an instance of AuditDayIntegrity from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in findings (list)
        _items = []
        if self.findings:
            for _item_findings in self.findings:
                if _item_findings:
                    _items.append(_item_findings.to_dict())
            _dict['findings'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AuditDayIntegrity from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "date": obj.get("date"),
            "eventCount": obj.get("eventCount"),
            "findings": [AuditChainFinding.from_dict(_item) for _item in obj["findings"]] if obj.get("findings") is not None else None,
            "lastHash": obj.get("lastHash")
        })
        return _obj


