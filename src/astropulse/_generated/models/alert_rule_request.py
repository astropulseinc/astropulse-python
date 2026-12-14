# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from astropulse._generated.models.alert_delivery import AlertDelivery
from astropulse._generated.models.cost_alert_thresholds import CostAlertThresholds
from astropulse._generated.models.vulnerability_alert_thresholds import VulnerabilityAlertThresholds
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class AlertRuleRequest(BaseModel):
    """
    AlertRuleRequest
    """ # noqa: E501
    cooldown_days: Optional[Annotated[int, Field(le=365, strict=True, ge=0)]] = Field(default=None, description="cooldownDays is the number of days, up to 365, before an alert about the same cluster is sent again unless it has become much worse. Omitted or 0 uses the platform's value.", alias="cooldownDays")
    cost: Optional[CostAlertThresholds] = Field(default=None, description="cost holds the thresholds for cost alerts; allowed only for `cost-alerts`. Omitted uses the platform's values.")
    delivery: Optional[AlertDelivery] = Field(default=None, description="delivery is how the organization receives the topic's alerts. Omitted uses the topic's own: `Digest` for `security-alerts`, `PerCluster` for `cost-alerts`.")
    enabled: StrictBool = Field(description="enabled reports whether the organization's alerts on the topic are turned on.")
    vulnerability: Optional[VulnerabilityAlertThresholds] = Field(default=None, description="vulnerability holds the thresholds for security alerts; allowed only for `security-alerts`. Omitted uses the platform's values.")
    __properties: ClassVar[List[str]] = ["cooldownDays", "cost", "delivery", "enabled", "vulnerability"]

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
        """Create an instance of AlertRuleRequest from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of cost
        if self.cost:
            _dict['cost'] = self.cost.to_dict()
        # override the default output from pydantic by calling `to_dict()` of vulnerability
        if self.vulnerability:
            _dict['vulnerability'] = self.vulnerability.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AlertRuleRequest from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "cooldownDays": obj.get("cooldownDays"),
            "cost": CostAlertThresholds.from_dict(obj["cost"]) if obj.get("cost") is not None else None,
            "delivery": obj.get("delivery"),
            "enabled": obj.get("enabled"),
            "vulnerability": VulnerabilityAlertThresholds.from_dict(obj["vulnerability"]) if obj.get("vulnerability") is not None else None
        })
        return _obj


