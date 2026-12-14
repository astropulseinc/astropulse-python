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
from astropulse._generated.models.model_format import ModelFormat
from astropulse._generated.models.model_serving_adapters import ModelServingAdapters
from astropulse._generated.models.suggested_model import SuggestedModel
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelServingRuntime(BaseModel):
    """
    ModelServingRuntime
    """ # noqa: E501
    adapters: Optional[ModelServingAdapters] = Field(default=None, description="adapters says whether the runtime serves `source.model.adapters` beside the model: `Served`, or `NotServed` with `adaptersReason`.")
    adapters_reason: Optional[StrictStr] = Field(default=None, description="adaptersReason says which runtimes serve adapters, when this one does not; absent when it does.", alias="adaptersReason")
    engines: Optional[List[StrictStr]] = Field(default=None, description="engines are the short names `source.model.runtime.engine` also takes for the runtime, lowercase, such as `sklearn`; absent when it has none.")
    formats: Optional[List[ModelFormat]] = Field(default=None, description="formats are the `source.model.format` values the runtime serves; the first is the one a model choosing this runtime sets.")
    label: Optional[StrictStr] = Field(default=None, description="label is the runtime's name for people, such as `scikit-learn`.")
    name: Optional[StrictStr] = Field(default=None, description="name is the runtime's name on the cluster, as `source.model.runtime.engine` takes it, such as `kserve-sklearnserver`.")
    reads: Optional[StrictStr] = Field(default=None, description="reads says which files the runtime loads from the folder `source.model.uri` names, and where they sit in it.")
    serves: Optional[StrictStr] = Field(default=None, description="serves says in a few words what kind of model the runtime serves, such as `Chat and text generation`.")
    suggested_models: Optional[List[SuggestedModel]] = Field(default=None, description="suggestedModels are models to start from on this runtime, in the order to offer them; absent when it suggests none.", alias="suggestedModels")
    __properties: ClassVar[List[str]] = ["adapters", "adaptersReason", "engines", "formats", "label", "name", "reads", "serves", "suggestedModels"]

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
        """Create an instance of ModelServingRuntime from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in suggested_models (list)
        _items = []
        if self.suggested_models:
            for _item_suggested_models in self.suggested_models:
                if _item_suggested_models:
                    _items.append(_item_suggested_models.to_dict())
            _dict['suggestedModels'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ModelServingRuntime from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "adapters": obj.get("adapters"),
            "adaptersReason": obj.get("adaptersReason"),
            "engines": obj.get("engines"),
            "formats": obj.get("formats"),
            "label": obj.get("label"),
            "name": obj.get("name"),
            "reads": obj.get("reads"),
            "serves": obj.get("serves"),
            "suggestedModels": [SuggestedModel.from_dict(_item) for _item in obj["suggestedModels"]] if obj.get("suggestedModels") is not None else None
        })
        return _obj


