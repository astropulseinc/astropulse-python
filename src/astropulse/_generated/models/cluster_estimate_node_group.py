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
from astropulse._generated.models.accelerator_attachment import AcceleratorAttachment
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterEstimateNodeGroup(BaseModel):
    """
    ClusterEstimateNodeGroup
    """ # noqa: E501
    accelerator: Optional[AcceleratorAttachment] = Field(default=None, description="The GPU each node carries, as in the create request. Without `machineTypes`, the group is priced on the machine a create picks for it.")
    availability_zones: Optional[List[StrictStr]] = Field(default=None, description="The availability zones, as in the create request. The machine picked for a GPU is offered in each of them (default: the zones a new cluster gets).", alias="availabilityZones")
    disk_size_gb: Optional[StrictInt] = Field(default=None, description="System disk size per node in GiB (defaults to 100 GiB).", alias="diskSizeGB")
    instance_type: Optional[StrictStr] = Field(default=None, description="How the nodes are bought, as the node group's `instanceType` in the create request.", alias="instanceType")
    machine_types: Optional[List[StrictStr]] = Field(default=None, description="The machine types, as in the create request. The group is priced on the first one, or on the cheapest for Spot.", alias="machineTypes")
    max_node: Optional[StrictInt] = Field(default=None, description="Maximum number of nodes in the group.", alias="maxNode")
    min_node: Optional[StrictInt] = Field(default=None, description="Minimum number of nodes in the group.", alias="minNode")
    name: Optional[StrictStr] = Field(default=None, description="The node group's name.")
    __properties: ClassVar[List[str]] = ["accelerator", "availabilityZones", "diskSizeGB", "instanceType", "machineTypes", "maxNode", "minNode", "name"]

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
        """Create an instance of ClusterEstimateNodeGroup from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of accelerator
        if self.accelerator:
            _dict['accelerator'] = self.accelerator.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ClusterEstimateNodeGroup from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "accelerator": AcceleratorAttachment.from_dict(obj["accelerator"]) if obj.get("accelerator") is not None else None,
            "availabilityZones": obj.get("availabilityZones"),
            "diskSizeGB": obj.get("diskSizeGB"),
            "instanceType": obj.get("instanceType"),
            "machineTypes": obj.get("machineTypes"),
            "maxNode": obj.get("maxNode"),
            "minNode": obj.get("minNode"),
            "name": obj.get("name")
        })
        return _obj


