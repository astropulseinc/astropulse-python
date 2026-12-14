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
from astropulse._generated.models.training_recipe_size_band import TrainingRecipeSizeBand
from astropulse._generated.models.training_resources import TrainingResources
from astropulse._generated.models.training_workspace import TrainingWorkspace
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingRecipeDefaults(BaseModel):
    """
    TrainingRecipeDefaults
    """ # noqa: E501
    max_duration: Optional[StrictStr] = Field(default=None, description="maxDuration is how long a run's code may run, summed across its restarts, before the run is stopped and fails, such as 24h.", alias="maxDuration")
    resources: Optional[TrainingResources] = Field(default=None, description="resources is the default hardware of a run that sets no `resources`, when the base model's size is not known or the recipe gives no size bands; absent when the recipe sets none, so the run takes one node with no GPU.")
    size_bands: Optional[List[TrainingRecipeSizeBand]] = Field(default=None, description="sizeBands are the default hardware of a run that sets no `resources`, by the size of its base model's files, smallest first: the run takes the first band its model fits, else the last. A run's own `resources` replace them. Absent when the recipe gives none.", alias="sizeBands")
    workspace: Optional[TrainingWorkspace] = Field(default=None, description="workspace is the volume a run keeps its inputs, checkpoints and output on, when the run leaves `workspace` out.")
    __properties: ClassVar[List[str]] = ["maxDuration", "resources", "sizeBands", "workspace"]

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
        """Create an instance of TrainingRecipeDefaults from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in size_bands (list)
        _items = []
        if self.size_bands:
            for _item_size_bands in self.size_bands:
                if _item_size_bands:
                    _items.append(_item_size_bands.to_dict())
            _dict['sizeBands'] = _items
        # override the default output from pydantic by calling `to_dict()` of workspace
        if self.workspace:
            _dict['workspace'] = self.workspace.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TrainingRecipeDefaults from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "maxDuration": obj.get("maxDuration"),
            "resources": TrainingResources.from_dict(obj["resources"]) if obj.get("resources") is not None else None,
            "sizeBands": [TrainingRecipeSizeBand.from_dict(_item) for _item in obj["sizeBands"]] if obj.get("sizeBands") is not None else None,
            "workspace": TrainingWorkspace.from_dict(obj["workspace"]) if obj.get("workspace") is not None else None
        })
        return _obj


