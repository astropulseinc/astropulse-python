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
from astropulse._generated.models.addon_field_condition import AddonFieldCondition
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class AddonNoneChoice(BaseModel):
    """
    AddonNoneChoice
    """ # noqa: E501
    description: Optional[StrictStr] = Field(default=None, description="description says what the choice does.")
    label: Optional[StrictStr] = Field(default=None, description="label names the choice in the list, such as `None (CPU only)`.")
    omits: Optional[StrictStr] = Field(default=None, description="omits is the dotted path the choice leaves out: the setting itself, or a block that holds it, such as `resources`, with every setting in that block. Every block that contains the path is still sent, as `{}` when nothing else in it is set. A saved configuration shows, of the choices offered, the one with the shortest `omits` it lacks.")
    visible_when: Optional[AddonFieldCondition] = Field(default=None, description="visibleWhen is when the choice is offered; absent when it always is.", alias="visibleWhen")
    __properties: ClassVar[List[str]] = ["description", "label", "omits", "visibleWhen"]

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
        """Create an instance of AddonNoneChoice from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of visible_when
        if self.visible_when:
            _dict['visibleWhen'] = self.visible_when.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AddonNoneChoice from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "description": obj.get("description"),
            "label": obj.get("label"),
            "omits": obj.get("omits"),
            "visibleWhen": AddonFieldCondition.from_dict(obj["visibleWhen"]) if obj.get("visibleWhen") is not None else None
        })
        return _obj


