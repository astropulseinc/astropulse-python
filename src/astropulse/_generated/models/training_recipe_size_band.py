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
from astropulse._generated.models.training_resources import TrainingResources
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingRecipeSizeBand(BaseModel):
    """
    TrainingRecipeSizeBand
    """ # noqa: E501
    label: Optional[StrictStr] = Field(default=None, description="label says the band in one plain line, such as `Default for models up to 0.5 GiB: no GPU, 24 GiB memory`.")
    max_model_size_gib: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="maxModelSizeGib is the largest total size of the base model's files, in GiB, the band is for.", alias="maxModelSizeGib")
    resources: Optional[TrainingResources] = Field(default=None, description="resources is the default hardware of a run of a model in the band.")
    __properties: ClassVar[List[str]] = ["label", "maxModelSizeGib", "resources"]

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
        """Create an instance of TrainingRecipeSizeBand from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of resources
        if self.resources:
            _dict['resources'] = self.resources.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TrainingRecipeSizeBand from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "label": obj.get("label"),
            "maxModelSizeGib": obj.get("maxModelSizeGib"),
            "resources": TrainingResources.from_dict(obj["resources"]) if obj.get("resources") is not None else None
        })
        return _obj


