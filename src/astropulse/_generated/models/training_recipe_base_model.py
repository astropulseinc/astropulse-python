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
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingRecipeBaseModel(BaseModel):
    """
    TrainingRecipeBaseModel
    """ # noqa: E501
    description: Optional[StrictStr] = Field(default=None, description="description says in one line what the model suits, in the recipe's words, such as `Small and fast, good to try first`.")
    label: Optional[StrictStr] = Field(default=None, description="label is the model's name for people.")
    size_gib: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="sizeGib is the total size of the model's files in GiB, as the recipe gives it; `defaults.sizeBands` says what hardware a run of a model that size gets.", alias="sizeGib")
    uri: Optional[StrictStr] = Field(default=None, description="uri is the model's address, as `source.training.baseModel.uri` takes it, such as `hf://Qwen/Qwen3-0.6B`.")
    __properties: ClassVar[List[str]] = ["description", "label", "sizeGib", "uri"]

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
        """Create an instance of TrainingRecipeBaseModel from a JSON string"""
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
        """Create an instance of TrainingRecipeBaseModel from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "description": obj.get("description"),
            "label": obj.get("label"),
            "sizeGib": obj.get("sizeGib"),
            "uri": obj.get("uri")
        })
        return _obj


