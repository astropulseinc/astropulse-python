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
    cpu: Optional[StrictStr] = Field(default=None, description="cpu is each node's CPU, as a Kubernetes quantity such as `8` or `500m`. Omitted, the training runtime's own.")
    memory: Optional[StrictStr] = Field(default=None, description="memory is each node's memory, as a Kubernetes quantity such as `64Gi`. Omitted, the training runtime's own.")
    node_count: Optional[Annotated[int, Field(le=1024, strict=True, ge=1)]] = Field(default=1, description="nodeCount is how many nodes the run spans, from 1 to 1024. Omitted, 1.", alias="nodeCount")
    __properties: ClassVar[List[str]] = ["accelerator", "cpu", "memory", "nodeCount"]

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
            "nodeCount": obj.get("nodeCount") if obj.get("nodeCount") is not None else 1
        })
        return _obj


