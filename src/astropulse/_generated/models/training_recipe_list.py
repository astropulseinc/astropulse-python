# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.notice import Notice
from astropulse._generated.models.training_recipe import TrainingRecipe
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingRecipeList(BaseModel):
    """
    TrainingRecipeList
    """ # noqa: E501
    next_page_token: Optional[StrictStr] = Field(default=None, description="nextPageToken continues the listing as `pageToken`; absent on the last page.", alias="nextPageToken")
    notice: Optional[Notice] = Field(default=None, description="notice says why `recipes` is empty and the one step that resolves it, such as installing the model-training add-on; absent when the cluster offers recipes.")
    recipes: Optional[List[TrainingRecipe]] = Field(default=None, description="recipes are the page's recipes.")
    reported_at: Optional[datetime] = Field(default=None, description="reportedAt is when the cluster last reported the recipes it offers; absent when it has not reported them, so what it offers is not known and the list is empty.", alias="reportedAt")
    __properties: ClassVar[List[str]] = ["nextPageToken", "notice", "recipes", "reportedAt"]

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
        """Create an instance of TrainingRecipeList from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of notice
        if self.notice:
            _dict['notice'] = self.notice.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in recipes (list)
        _items = []
        if self.recipes:
            for _item_recipes in self.recipes:
                if _item_recipes:
                    _items.append(_item_recipes.to_dict())
            _dict['recipes'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TrainingRecipeList from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "nextPageToken": obj.get("nextPageToken"),
            "notice": Notice.from_dict(obj["notice"]) if obj.get("notice") is not None else None,
            "recipes": [TrainingRecipe.from_dict(_item) for _item in obj["recipes"]] if obj.get("recipes") is not None else None,
            "reportedAt": obj.get("reportedAt")
        })
        return _obj


