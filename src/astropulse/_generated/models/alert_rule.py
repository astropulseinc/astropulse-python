# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.addon_configuration_field import AddonConfigurationField
from astropulse._generated.models.alert_delivery import AlertDelivery
from astropulse._generated.models.cost_alert_thresholds import CostAlertThresholds
from astropulse._generated.models.notification_topic import NotificationTopic
from astropulse._generated.models.vulnerability_alert_thresholds import VulnerabilityAlertThresholds
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class AlertRule(BaseModel):
    """
    AlertRule
    """ # noqa: E501
    configuration: Optional[List[AddonConfigurationField]] = Field(default=None, description="configuration is what a request for this topic sets, flattened to dotted paths, each with its label, help and bounds.")
    cooldown_days: Optional[StrictInt] = Field(default=None, description="cooldownDays is the number of days before an alert about the same cluster is sent again, unless it has become much worse.", alias="cooldownDays")
    cost: Optional[CostAlertThresholds] = Field(default=None, description="cost holds the thresholds for cost alerts, present when `topic` is `cost-alerts`.")
    delivery: Optional[AlertDelivery] = Field(default=None, description="delivery is how the organization receives the topic's alerts.")
    enabled: Optional[StrictBool] = Field(default=None, description="enabled reports whether the organization's alerts on the topic are turned on.")
    topic: Optional[NotificationTopic] = Field(default=None, description="topic is the alert topic the rule applies to: `security-alerts` or `cost-alerts`.")
    update_time: Optional[StrictStr] = Field(default=None, description="updateTime is when the organization last changed the rule; absent while it uses the platform's values.", alias="updateTime")
    vulnerability: Optional[VulnerabilityAlertThresholds] = Field(default=None, description="vulnerability holds the thresholds for security alerts, present when `topic` is `security-alerts`.")
    __properties: ClassVar[List[str]] = ["configuration", "cooldownDays", "cost", "delivery", "enabled", "topic", "updateTime", "vulnerability"]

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
        """Create an instance of AlertRule from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in configuration (list)
        _items = []
        if self.configuration:
            for _item_configuration in self.configuration:
                if _item_configuration:
                    _items.append(_item_configuration.to_dict())
            _dict['configuration'] = _items
        # override the default output from pydantic by calling `to_dict()` of cost
        if self.cost:
            _dict['cost'] = self.cost.to_dict()
        # override the default output from pydantic by calling `to_dict()` of vulnerability
        if self.vulnerability:
            _dict['vulnerability'] = self.vulnerability.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AlertRule from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "configuration": [AddonConfigurationField.from_dict(_item) for _item in obj["configuration"]] if obj.get("configuration") is not None else None,
            "cooldownDays": obj.get("cooldownDays"),
            "cost": CostAlertThresholds.from_dict(obj["cost"]) if obj.get("cost") is not None else None,
            "delivery": obj.get("delivery"),
            "enabled": obj.get("enabled"),
            "topic": obj.get("topic"),
            "updateTime": obj.get("updateTime"),
            "vulnerability": VulnerabilityAlertThresholds.from_dict(obj["vulnerability"]) if obj.get("vulnerability") is not None else None
        })
        return _obj


