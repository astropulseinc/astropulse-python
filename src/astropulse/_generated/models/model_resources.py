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
from astropulse._generated.models.model_accelerator import ModelAccelerator
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelResources(BaseModel):
    """
    ModelResources
    """ # noqa: E501
    accelerator: Optional[ModelAccelerator] = Field(default=None, description="The accelerator one replica needs, named the way the cluster's node groups name theirs.")
    cpu: Optional[StrictStr] = Field(default=None, description="The CPU budget for one replica, as a Kubernetes quantity (\"2\", \"500m\"). Left unset, a generative model gets 3 per GPU on GPUs and 3 on CPU, and any other model its serving runtime's default, 1 for the predictive runtimes. It matters most for CPU inference, where the runtime's throughput is the core count.")
    instance_types: Optional[List[StrictStr]] = Field(default=None, description="The machine types a replica on CPU may run on, by the node.kubernetes.io/instance-type label of their nodes, at most 16. Left unset, a generative model on CPU runs on machines whose CPU has AVX-512, which vLLM's full CPU kernels need, and any other model wherever it fits. A GPU replica's machines follow its accelerator.", alias="instanceTypes")
    memory: Optional[StrictStr] = Field(default=None, description="The memory limit for one replica, as a Kubernetes quantity (\"4Gi\"). Defaults to 6Gi for a generative model on AstroPulse's vLLM on CPU, 4Gi on any other runtime on CPU, 8Gi on a GPU, and 2Gi for a predictive model; raise it when a replica runs out of memory.")
    shared_memory: Optional[StrictStr] = Field(default=None, description="The replica's /dev/shm, a memory-backed volume, as a Kubernetes quantity (\"8Gi\"). Defaults to half the memory on a replica with more than one GPU, whose GPUs share data through it, and none otherwise. It counts against memory.", alias="sharedMemory")
    __properties: ClassVar[List[str]] = ["accelerator", "cpu", "instanceTypes", "memory", "sharedMemory"]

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
        """Create an instance of ModelResources from a JSON string"""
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
        """Create an instance of ModelResources from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "accelerator": ModelAccelerator.from_dict(obj["accelerator"]) if obj.get("accelerator") is not None else None,
            "cpu": obj.get("cpu"),
            "instanceTypes": obj.get("instanceTypes"),
            "memory": obj.get("memory"),
            "sharedMemory": obj.get("sharedMemory")
        })
        return _obj


