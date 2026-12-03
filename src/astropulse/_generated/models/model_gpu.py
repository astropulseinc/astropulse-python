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
from typing_extensions import Annotated
from astropulse._generated.models.workload_capacity_type import WorkloadCapacityType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelGPU(BaseModel):
    """
    ModelGPU
    """ # noqa: E501
    capacity_type: Optional[WorkloadCapacityType] = Field(default=None, description="How a replica's GPU node is bought.", alias="capacityType")
    count_per_replica: Optional[Annotated[int, Field(le=64, strict=True, ge=1)]] = Field(default=None, description="How many devices one replica needs.", alias="countPerReplica")
    model: Optional[StrictStr] = Field(default=None, description="The normalized GPU model (l4, a10g, a100, h100, ...), as the machine catalog names it.")
    vendor: Optional[StrictStr] = Field(default='nvidia', description="The GPU vendor: nvidia or amd.")
    __properties: ClassVar[List[str]] = ["capacityType", "countPerReplica", "model", "vendor"]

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
        """Create an instance of ModelGPU from a JSON string"""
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
        """Create an instance of ModelGPU from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "capacityType": obj.get("capacityType"),
            "countPerReplica": obj.get("countPerReplica"),
            "model": obj.get("model"),
            "vendor": obj.get("vendor") if obj.get("vendor") is not None else 'nvidia'
        })
        return _obj


