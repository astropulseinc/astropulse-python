# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import date
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class K8sVersionSupportWindow(BaseModel):
    """
    K8sVersionSupportWindow
    """ # noqa: E501
    extended_support_charged: Optional[StrictBool] = Field(default=None, description="True when the provider charges more while a cluster runs this version in extended support.", alias="extendedSupportCharged")
    extended_support_ends_at: Optional[date] = Field(default=None, description="The date extended support of this version ends; absent when the provider offers none.", alias="extendedSupportEndsAt")
    kubernetes_version: Optional[StrictStr] = Field(default=None, description="The Kubernetes minor version, for example \"1.33\".", alias="kubernetesVersion")
    standard_support_ends_at: Optional[date] = Field(default=None, description="The date standard support of this version ends.", alias="standardSupportEndsAt")
    __properties: ClassVar[List[str]] = ["extendedSupportCharged", "extendedSupportEndsAt", "kubernetesVersion", "standardSupportEndsAt"]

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
        """Create an instance of K8sVersionSupportWindow from a JSON string"""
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
        """Create an instance of K8sVersionSupportWindow from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "extendedSupportCharged": obj.get("extendedSupportCharged"),
            "extendedSupportEndsAt": obj.get("extendedSupportEndsAt"),
            "kubernetesVersion": obj.get("kubernetesVersion"),
            "standardSupportEndsAt": obj.get("standardSupportEndsAt")
        })
        return _obj


