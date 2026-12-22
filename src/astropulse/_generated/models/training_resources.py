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
from astropulse._generated.models.training_accelerator import TrainingAccelerator
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingResources(BaseModel):
    """
    TrainingResources
    """ # noqa: E501
    accelerator: Optional[TrainingAccelerator] = Field(default=None, description="accelerator is the accelerator each node of the run needs. Omitted, the run takes no GPU.")
    cpu: Optional[StrictStr] = Field(default=None, description="cpu is each node's CPU, as a Kubernetes quantity such as `8` or `500m`. Omitted, a Recipe run's recipe default for its base model's size, else 3 per GPU, else 2. A run without GPUs on a PyTorch runtime starts one process per node, computing on as many threads as the node's whole cores (`OMP_NUM_THREADS`, which `container.env` may set).")
    memory: Optional[StrictStr] = Field(default=None, description="memory is each node's memory, as a Kubernetes quantity such as `64Gi`; half of it is the node's `/dev/shm` unless `sharedMemory` is set. Omitted, a Recipe run's recipe default for its base model's size, else 8Gi per GPU, else 8Gi.")
    node_count: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=1, description="nodeCount is how many nodes the run spans, at least 1. Omitted, 1.", alias="nodeCount")
    processes_per_node: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=None, description="processesPerNode is how many training processes each node of a container run starts, at least 1, read by a PyTorch runtime such as `astro-pytorch`; a JAX runtime starts one per node. Omitted, one per GPU on a node with GPUs, as PyTorch's distributed training runs, and 1 on a node without: that one process trains on every core the node is given (`OMP_NUM_THREADS`), where one process per core would each load the whole model. A recipe sets its own.", alias="processesPerNode")
    shared_memory: Optional[StrictStr] = Field(default=None, description="sharedMemory is each node's /dev/shm, a memory-backed volume, as a Kubernetes quantity such as `16Gi`. Omitted, half of memory, for the data loader's workers and the GPUs' collectives; it counts against memory.", alias="sharedMemory")
    __properties: ClassVar[List[str]] = ["accelerator", "cpu", "memory", "nodeCount", "processesPerNode", "sharedMemory"]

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
        """Create an instance of TrainingResources from a JSON string"""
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
        """Create an instance of TrainingResources from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "accelerator": TrainingAccelerator.from_dict(obj["accelerator"]) if obj.get("accelerator") is not None else None,
            "cpu": obj.get("cpu"),
            "memory": obj.get("memory"),
            "nodeCount": obj.get("nodeCount") if obj.get("nodeCount") is not None else 1,
            "processesPerNode": obj.get("processesPerNode"),
            "sharedMemory": obj.get("sharedMemory")
        })
        return _obj


