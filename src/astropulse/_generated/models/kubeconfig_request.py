# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from astropulse._generated.models.credentials import Credentials
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class KubeconfigRequest(BaseModel):
    """
    KubeconfigRequest
    """ # noqa: E501
    cluster_name: Annotated[str, Field(min_length=1, strict=True, max_length=50)] = Field(description="The cluster name (required, 1-50 characters, valid DNS name)", alias="clusterName")
    credentials: Optional[Credentials] = Field(default=None, description="The cloud provider authentication credentials (optional).")
    duration: Optional[StrictStr] = Field(default=None, description="How long the kubeconfig is valid, as a duration such as 1h; one of the cluster's kubeconfigAccess.lifetimes, defaulting to its defaultLifetime when left out.", json_schema_extra={"examples": ["1h"]})
    native: Optional[StrictBool] = Field(default=None, description="When true, returns a kubeconfig that signs in with your own cloud identity through your cloud provider's command-line tool instead of astroctl; it carries no AstroPulse credential and the response's message says what it needs.")
    __properties: ClassVar[List[str]] = ["clusterName", "credentials", "duration", "native"]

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
        """Create an instance of KubeconfigRequest from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of credentials
        if self.credentials:
            _dict['credentials'] = self.credentials.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of KubeconfigRequest from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "clusterName": obj.get("clusterName"),
            "credentials": Credentials.from_dict(obj["credentials"]) if obj.get("credentials") is not None else None,
            "duration": obj.get("duration"),
            "native": obj.get("native")
        })
        return _obj


