# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional, Union
from astropulse._generated.models.accelerator_offer_availability import AcceleratorOfferAvailability
from astropulse._generated.models.model_gpu_need import ModelGPUNeed
from astropulse._generated.models.notice import Notice
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class SuggestedModel(BaseModel):
    """
    SuggestedModel
    """ # noqa: E501
    availability: Optional[AcceleratorOfferAvailability] = Field(default=None, description="availability says whether the cluster can place a replica of the model: `Available`, `Unavailable` when it cannot place the GPU the model needs, or `Unknown` when its GPU capacity could not be checked. A model that needs a GPU is judged on a request for one GPU of any model, so the GPU's memory is not compared with the model's size; the dry run of the model does that. A model that serves on CPU is always `Available`. Absent on a training recipe's suggestion.")
    availability_notice: Optional[Notice] = Field(default=None, description="availabilityNotice says why the model is not `Available`, with the step that resolves it when there is one; absent when it is.", alias="availabilityNotice")
    description: Optional[StrictStr] = Field(default=None, description="description says in one line what the model suits, such as `Small and fast, good to try first`.")
    gpu_need: Optional[ModelGPUNeed] = Field(default=None, description="gpuNeed says whether the model needs a GPU to serve: `Required`, or `Optional` when it also serves on CPU. Absent on a training recipe's suggestion.", alias="gpuNeed")
    label: Optional[StrictStr] = Field(default=None, description="label is the model's name for people.")
    size_gib: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="sizeGib is the total size of the model's files in GiB; on a training recipe, `defaults.sizeBands` says what hardware a run of a model that size gets.", alias="sizeGib")
    uri: Optional[StrictStr] = Field(default=None, description="uri is the model's address, as `source.training.baseModel.uri` or `source.model.uri` takes it, such as `hf://Qwen/Qwen3-0.6B`.")
    __properties: ClassVar[List[str]] = ["availability", "availabilityNotice", "description", "gpuNeed", "label", "sizeGib", "uri"]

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
        """Create an instance of SuggestedModel from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of availability_notice
        if self.availability_notice:
            _dict['availabilityNotice'] = self.availability_notice.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of SuggestedModel from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "availability": obj.get("availability"),
            "availabilityNotice": Notice.from_dict(obj["availabilityNotice"]) if obj.get("availabilityNotice") is not None else None,
            "description": obj.get("description"),
            "gpuNeed": obj.get("gpuNeed"),
            "label": obj.get("label"),
            "sizeGib": obj.get("sizeGib"),
            "uri": obj.get("uri")
        })
        return _obj


