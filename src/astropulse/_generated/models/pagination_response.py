# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class PaginationResponse(BaseModel):
    """
    PaginationResponse
    """ # noqa: E501
    has_next: Optional[StrictBool] = Field(default=None, description="hasNext is true when a page follows this one.", alias="hasNext")
    page: Optional[StrictInt] = Field(default=None, description="page is this page's number, counting from 1.")
    page_size: Optional[StrictInt] = Field(default=None, description="pageSize is the most items a page holds.", alias="pageSize")
    total_items: Optional[StrictInt] = Field(default=None, description="totalItems is the number of items across all pages.", alias="totalItems")
    total_pages: Optional[StrictInt] = Field(default=None, description="totalPages is the number of pages.", alias="totalPages")
    __properties: ClassVar[List[str]] = ["hasNext", "page", "pageSize", "totalItems", "totalPages"]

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
        """Create an instance of PaginationResponse from a JSON string"""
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
        """Create an instance of PaginationResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "hasNext": obj.get("hasNext"),
            "page": obj.get("page"),
            "pageSize": obj.get("pageSize"),
            "totalItems": obj.get("totalItems"),
            "totalPages": obj.get("totalPages")
        })
        return _obj


