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
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelTrainingStepResources(BaseModel):
    """
    ModelTrainingStepResources
    """ # noqa: E501
    cpu: Optional[StrictStr] = Field(default='250m', description="cpu is the CPU each step is given, as a Kubernetes quantity such as 250m; a step may use more when the node has it idle. Left out, 250m: a download or a copy waits on the network, not the CPU.")
    memory: Optional[StrictStr] = Field(default='512Mi', description="memory is the memory each step is given, as a Kubernetes quantity such as 512Mi. Left out, 512Mi: what a download or a copy holds at once with the platform's parallel reads.")
    memory_limit: Optional[StrictStr] = Field(default='4Gi', description="memoryLimit is the most memory a step may use before it is stopped, as a Kubernetes quantity such as 4Gi, at least `memory`. Left out, 4Gi: room for a bucket copy of 8 files over 16 streams each, or a Hugging Face download, with several times their usual peak to spare.", alias="memoryLimit", json_schema_extra={"examples": ["4Gi"]})
    __properties: ClassVar[List[str]] = ["cpu", "memory", "memoryLimit"]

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
        """Create an instance of ModelTrainingStepResources from a JSON string"""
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
        """Create an instance of ModelTrainingStepResources from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "cpu": obj.get("cpu") if obj.get("cpu") is not None else '250m',
            "memory": obj.get("memory") if obj.get("memory") is not None else '512Mi',
            "memoryLimit": obj.get("memoryLimit") if obj.get("memoryLimit") is not None else '4Gi'
        })
        return _obj


