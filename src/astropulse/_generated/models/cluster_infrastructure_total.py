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
from astropulse._generated.models.cluster_cost_part import ClusterCostPart
from astropulse._generated.models.cluster_infrastructure_excluded import ClusterInfrastructureExcluded
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterInfrastructureTotal(BaseModel):
    """
    ClusterInfrastructureTotal
    """ # noqa: E501
    breakdown: Optional[List[ClusterCostPart]] = Field(default=None, description="The total by part of the cluster, in the order to show them. The parts add up to the total; one with no price is absent.")
    currency: Optional[StrictStr] = Field(default=None, description="The ISO 4217 code for the total: your price sheet's currency when you send one.")
    excluded: Optional[List[ClusterInfrastructureExcluded]] = Field(default=None, description="What is left out of the total, and why.")
    hourly_max: Optional[StrictStr] = Field(default=None, description="The total per hour at the maximum node counts, in `currency`.", alias="hourlyMax")
    hourly_min: Optional[StrictStr] = Field(default=None, description="The total per hour at the minimum node counts, in `currency`.", alias="hourlyMin")
    monthly_max: Optional[StrictStr] = Field(default=None, description="The total per month at the maximum node counts, in `currency`, at 730 hours a month.", alias="monthlyMax")
    monthly_min: Optional[StrictStr] = Field(default=None, description="The total per month at the minimum node counts, in `currency`, at 730 hours a month.", alias="monthlyMin")
    __properties: ClassVar[List[str]] = ["breakdown", "currency", "excluded", "hourlyMax", "hourlyMin", "monthlyMax", "monthlyMin"]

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
        """Create an instance of ClusterInfrastructureTotal from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in breakdown (list)
        _items = []
        if self.breakdown:
            for _item_breakdown in self.breakdown:
                if _item_breakdown:
                    _items.append(_item_breakdown.to_dict())
            _dict['breakdown'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in excluded (list)
        _items = []
        if self.excluded:
            for _item_excluded in self.excluded:
                if _item_excluded:
                    _items.append(_item_excluded.to_dict())
            _dict['excluded'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ClusterInfrastructureTotal from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "breakdown": [ClusterCostPart.from_dict(_item) for _item in obj["breakdown"]] if obj.get("breakdown") is not None else None,
            "currency": obj.get("currency"),
            "excluded": [ClusterInfrastructureExcluded.from_dict(_item) for _item in obj["excluded"]] if obj.get("excluded") is not None else None,
            "hourlyMax": obj.get("hourlyMax"),
            "hourlyMin": obj.get("hourlyMin"),
            "monthlyMax": obj.get("monthlyMax"),
            "monthlyMin": obj.get("monthlyMin")
        })
        return _obj


