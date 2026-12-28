# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.notice import Notice
from astropulse._generated.models.training_recipe_error import TrainingRecipeError
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterAddonModelTrainingReadiness(BaseModel):
    """
    ClusterAddonModelTrainingReadiness
    """ # noqa: E501
    notices: Optional[List[Notice]] = Field(default=None, description="notices say why training cannot run yet, each with the one step that resolves it; absent when `ready` is true or not known.")
    ready: Optional[StrictBool] = Field(default=None, description="ready is whether training applications can run on the cluster now: the add-on's health checks pass and its configuration names what a run needs. Absent when it is not known: the add-on is still being installed, or its health is not reported.")
    recipe_count: Optional[StrictInt] = Field(default=None, description="recipeCount is how many training recipes the cluster offers that run on its nodes; absent when the cluster has not reported them, so the number is not known.", alias="recipeCount")
    recipe_errors: Optional[List[TrainingRecipeError]] = Field(default=None, description="recipeErrors are the cluster's recipes that are not offered or whose image runs on none of its nodes' architectures, each with why; absent when there are none.", alias="recipeErrors")
    recipes_notice: Optional[Notice] = Field(default=None, description="recipesNotice says why `recipeCount` is absent: the recipes could not be read just now, the cluster has not reported them yet, or its agent is too old to report them; absent when the count is known.", alias="recipesNotice")
    runtimes: Optional[List[StrictStr]] = Field(default=None, description="runtimes are the training runtimes a `Container` run on this cluster can name in `source.training.container.runtime`: `astro-pytorch`, each other built-in runtime the add-on has installed, such as `astro-jax`, and each of the cluster's own that a run can use; absent when the cluster has not reported them.")
    __properties: ClassVar[List[str]] = ["notices", "ready", "recipeCount", "recipeErrors", "recipesNotice", "runtimes"]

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
        """Create an instance of ClusterAddonModelTrainingReadiness from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in notices (list)
        _items = []
        if self.notices:
            for _item_notices in self.notices:
                if _item_notices:
                    _items.append(_item_notices.to_dict())
            _dict['notices'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in recipe_errors (list)
        _items = []
        if self.recipe_errors:
            for _item_recipe_errors in self.recipe_errors:
                if _item_recipe_errors:
                    _items.append(_item_recipe_errors.to_dict())
            _dict['recipeErrors'] = _items
        # override the default output from pydantic by calling `to_dict()` of recipes_notice
        if self.recipes_notice:
            _dict['recipesNotice'] = self.recipes_notice.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ClusterAddonModelTrainingReadiness from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "notices": [Notice.from_dict(_item) for _item in obj["notices"]] if obj.get("notices") is not None else None,
            "ready": obj.get("ready"),
            "recipeCount": obj.get("recipeCount"),
            "recipeErrors": [TrainingRecipeError.from_dict(_item) for _item in obj["recipeErrors"]] if obj.get("recipeErrors") is not None else None,
            "recipesNotice": Notice.from_dict(obj["recipesNotice"]) if obj.get("recipesNotice") is not None else None,
            "runtimes": obj.get("runtimes")
        })
        return _obj


