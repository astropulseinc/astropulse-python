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
from astropulse._generated.models.workload_capacity_type import WorkloadCapacityType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingRunCost(BaseModel):
    """
    TrainingRunCost
    """ # noqa: E501
    capacity_type: Optional[WorkloadCapacityType] = Field(default=None, description="capacityType is the purchase option the prices are for: OnDemand, or Spot for a pool that buys only Spot.", alias="capacityType")
    instance_type: Optional[StrictStr] = Field(default=None, description="instanceType is the instance each node is priced as, the cheapest priced one the GPU node pool launches for a node, such as g6.xlarge.", alias="instanceType")
    message: Optional[StrictStr] = Field(default=None, description="message says the estimate, or why there is none, in a sentence.")
    price_for_max_duration: Optional[StrictStr] = Field(default=None, description="priceForMaxDuration is every node's price for an hour times maxDuration, the time limit on the run's code, in USD; downloads, setup and publishing run outside that limit and are not counted.", alias="priceForMaxDuration")
    price_per_hour: Optional[StrictStr] = Field(default=None, description="pricePerHour is every node's price for an hour, in USD, such as 1.61.", alias="pricePerHour")
    __properties: ClassVar[List[str]] = ["capacityType", "instanceType", "message", "priceForMaxDuration", "pricePerHour"]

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
        """Create an instance of TrainingRunCost from a JSON string"""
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
        """Create an instance of TrainingRunCost from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "capacityType": obj.get("capacityType"),
            "instanceType": obj.get("instanceType"),
            "message": obj.get("message"),
            "priceForMaxDuration": obj.get("priceForMaxDuration"),
            "pricePerHour": obj.get("pricePerHour")
        })
        return _obj


