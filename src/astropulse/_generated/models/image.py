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
from typing_extensions import Annotated
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class Image(BaseModel):
    """
    Image
    """ # noqa: E501
    port: Optional[Annotated[int, Field(le=65535, strict=True, ge=1024)]] = Field(default=8080, description="port is the container port the application listens on, from 1024 to 65535; a replica takes traffic, and reads ready, only once something answers there. Omitted is 8080.")
    registry: Optional[StrictStr] = Field(default=None, description="registry is the registry host the image is pulled from, such as `ghcr.io`. Omitted pulls from Docker Hub.")
    repository: Optional[StrictStr] = Field(default=None, description="repository is the image's name within its registry, such as `astropulse/latency`.")
    tag: Optional[StrictStr] = Field(default=None, description="tag is the image tag to deploy, such as `v1.0.0`.")
    __properties: ClassVar[List[str]] = ["port", "registry", "repository", "tag"]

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
        """Create an instance of Image from a JSON string"""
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
        """Create an instance of Image from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "port": obj.get("port") if obj.get("port") is not None else 8080,
            "registry": obj.get("registry"),
            "repository": obj.get("repository"),
            "tag": obj.get("tag")
        })
        return _obj


