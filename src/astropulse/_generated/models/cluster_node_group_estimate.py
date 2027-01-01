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
from astropulse._generated.models.cluster_infrastructure_unpriced import ClusterInfrastructureUnpriced
from astropulse._generated.models.cluster_price_source import ClusterPriceSource
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterNodeGroupEstimate(BaseModel):
    """
    ClusterNodeGroupEstimate
    """ # noqa: E501
    currency: Optional[StrictStr] = Field(default=None, description="The ISO 4217 code for the rate and amounts.")
    disk_size_gb: Optional[StrictInt] = Field(default=None, description="Each node's system disk in GiB.", alias="diskSizeGB")
    group: Optional[ClusterCostGroup] = Field(default=None, description="The part of the cluster's cost the group is in: `ControlPlane` for a self-hosted control plane's machines, otherwise `Nodes`.")
    hourly_max: Optional[StrictStr] = Field(default=None, description="The group per hour at `maxNode` nodes, in `currency`.", alias="hourlyMax")
    hourly_min: Optional[StrictStr] = Field(default=None, description="The group per hour at `minNode` nodes, in `currency`.", alias="hourlyMin")
    hourly_rate: Optional[StrictStr] = Field(default=None, description="One node for an hour, a decimal in `currency`; absent when the group has no price.", alias="hourlyRate")
    instance_type: Optional[StrictStr] = Field(default=None, description="How the nodes are bought, as the node group's `instanceType` in the request.", alias="instanceType")
    machine_type: Optional[StrictStr] = Field(default=None, description="The machine type the group is priced on.", alias="machineType")
    max_node: Optional[StrictInt] = Field(default=None, description="How many nodes the maximum amounts are for, across all zones.", alias="maxNode")
    min_node: Optional[StrictInt] = Field(default=None, description="How many nodes the minimum amounts are for, across all zones.", alias="minNode")
    monthly_max: Optional[StrictStr] = Field(default=None, description="The group per month at `maxNode` nodes, in `currency`, at 730 hours a month.", alias="monthlyMax")
    monthly_min: Optional[StrictStr] = Field(default=None, description="The group per month at `minNode` nodes, in `currency`, at 730 hours a month.", alias="monthlyMin")
    name: Optional[StrictStr] = Field(default=None, description="The node group's name.")
    note: Optional[StrictStr] = Field(default=None, description="What to know about the price, such as a Reserved group priced at the On-Demand rate.")
    source: Optional[ClusterPriceSource] = Field(default=None, description="Where `hourlyRate` was read.")
    unpriced: Optional[ClusterInfrastructureUnpriced] = Field(default=None, description="Why the group has no `hourlyRate`.")
    __properties: ClassVar[List[str]] = ["currency", "diskSizeGB", "group", "hourlyMax", "hourlyMin", "hourlyRate", "instanceType", "machineType", "maxNode", "minNode", "monthlyMax", "monthlyMin", "name", "note", "source", "unpriced"]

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
        """Create an instance of ClusterNodeGroupEstimate from a JSON string"""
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
        """Create an instance of ClusterNodeGroupEstimate from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "currency": obj.get("currency"),
            "diskSizeGB": obj.get("diskSizeGB"),
            "group": obj.get("group"),
            "hourlyMax": obj.get("hourlyMax"),
            "hourlyMin": obj.get("hourlyMin"),
            "hourlyRate": obj.get("hourlyRate"),
            "instanceType": obj.get("instanceType"),
            "machineType": obj.get("machineType"),
            "maxNode": obj.get("maxNode"),
            "minNode": obj.get("minNode"),
            "monthlyMax": obj.get("monthlyMax"),
            "monthlyMin": obj.get("monthlyMin"),
            "name": obj.get("name"),
            "note": obj.get("note"),
            "source": obj.get("source"),
            "unpriced": obj.get("unpriced")
        })
        return _obj


