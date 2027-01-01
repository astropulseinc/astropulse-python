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
from astropulse._generated.models.cluster_cost_group import ClusterCostGroup
from astropulse._generated.models.cluster_infrastructure_item import ClusterInfrastructureItem
from astropulse._generated.models.cluster_infrastructure_unpriced import ClusterInfrastructureUnpriced
from astropulse._generated.models.cluster_price_source import ClusterPriceSource
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterInfrastructureCharge(BaseModel):
    """
    ClusterInfrastructureCharge
    """ # noqa: E501
    currency: Optional[StrictStr] = Field(default=None, description="The ISO 4217 code for the rates and amounts.")
    description: Optional[StrictStr] = Field(default=None, description="What this cluster is charged for and how the quantity is determined.")
    group: Optional[ClusterCostGroup] = Field(default=None, description="The part of the cluster's cost the charge is in, as in the total's `breakdown`.")
    hourly_max: Optional[StrictStr] = Field(default=None, description="The charge per hour at the maximum node count, in `currency`.", alias="hourlyMax")
    hourly_min: Optional[StrictStr] = Field(default=None, description="The charge per hour at the minimum node count, in `currency`.", alias="hourlyMin")
    hourly_rate: Optional[StrictStr] = Field(default=None, description="The price of one for an hour, a decimal in `currency`; absent when the charge has no price.", alias="hourlyRate")
    item: Optional[ClusterInfrastructureItem] = Field(default=None, description="What is charged for.")
    monthly_max: Optional[StrictStr] = Field(default=None, description="The charge per month at the maximum node count, in `currency`.", alias="monthlyMax")
    monthly_min: Optional[StrictStr] = Field(default=None, description="The charge per month at the minimum node count, in `currency`.", alias="monthlyMin")
    monthly_rate: Optional[StrictStr] = Field(default=None, description="The price of one for a month, a decimal in `currency`, at 730 hours a month; absent when the charge has no price.", alias="monthlyRate")
    quantity: Optional[StrictInt] = Field(default=None, description="How many units are charged at the minimum node count, when known.")
    quantity_max: Optional[StrictInt] = Field(default=None, description="How many are charged at the maximum node count, when different from `quantity`.", alias="quantityMax")
    read_time: Optional[StrictStr] = Field(default=None, description="When the rate was read from `source`.", alias="readTime")
    source: Optional[ClusterPriceSource] = Field(default=None, description="Where the rate was read.")
    unit: Optional[StrictStr] = Field(default=None, description="The unit `unitRate` is charged per (for example `GB`, or `disk-Mo` for a whole disk for a month).")
    unit_rate: Optional[StrictStr] = Field(default=None, description="The published rate per `unit` in `currency` for storage or usage-based charges.", alias="unitRate")
    unpriced: Optional[ClusterInfrastructureUnpriced] = Field(default=None, description="Why the charge has no `hourlyRate`.")
    __properties: ClassVar[List[str]] = ["currency", "description", "group", "hourlyMax", "hourlyMin", "hourlyRate", "item", "monthlyMax", "monthlyMin", "monthlyRate", "quantity", "quantityMax", "readTime", "source", "unit", "unitRate", "unpriced"]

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
        """Create an instance of ClusterInfrastructureCharge from a JSON string"""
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
        """Create an instance of ClusterInfrastructureCharge from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "currency": obj.get("currency"),
            "description": obj.get("description"),
            "group": obj.get("group"),
            "hourlyMax": obj.get("hourlyMax"),
            "hourlyMin": obj.get("hourlyMin"),
            "hourlyRate": obj.get("hourlyRate"),
            "item": obj.get("item"),
            "monthlyMax": obj.get("monthlyMax"),
            "monthlyMin": obj.get("monthlyMin"),
            "monthlyRate": obj.get("monthlyRate"),
            "quantity": obj.get("quantity"),
            "quantityMax": obj.get("quantityMax"),
            "readTime": obj.get("readTime"),
            "source": obj.get("source"),
            "unit": obj.get("unit"),
            "unitRate": obj.get("unitRate"),
            "unpriced": obj.get("unpriced")
        })
        return _obj


