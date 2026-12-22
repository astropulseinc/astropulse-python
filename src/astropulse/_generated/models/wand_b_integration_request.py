# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, SecretStr, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class WandBIntegrationRequest(BaseModel):
    """
    WandBIntegrationRequest
    """ # noqa: E501
    api_key: SecretStr = Field(description="apiKey is your W&B API key.", alias="apiKey")
    base_url: Optional[StrictStr] = Field(default=None, description="baseUrl is your W&B server's https:// URL, for W&B Dedicated Cloud or a self-hosted server. Left empty, W&B cloud.", alias="baseUrl", json_schema_extra={"examples": ["https://wandb.example.com"]})
    entity: Optional[StrictStr] = Field(default=None, description="entity is the W&B team or user runs report to when a run names none. Left empty, the API key's own user.", json_schema_extra={"examples": ["my-team"]})
    __properties: ClassVar[List[str]] = ["apiKey", "baseUrl", "entity"]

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
        """Create an instance of WandBIntegrationRequest from a JSON string"""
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
        """Create an instance of WandBIntegrationRequest from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "apiKey": obj.get("apiKey"),
            "baseUrl": obj.get("baseUrl"),
            "entity": obj.get("entity")
        })
        return _obj


