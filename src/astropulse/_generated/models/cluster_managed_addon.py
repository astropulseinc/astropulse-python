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
from astropulse._generated.models.managed_addon_version_status import ManagedAddonVersionStatus
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterManagedAddon(BaseModel):
    """
    ClusterManagedAddon
    """ # noqa: E501
    default_version: Optional[StrictStr] = Field(default=None, description="defaultVersion is the provider's default version for the cluster's Kubernetes version.", alias="defaultVersion")
    health: Optional[StrictStr] = Field(default=None, description="health is the add-on's own status as the provider reports it, such as `ACTIVE` or `DEGRADED`.")
    installed_version: Optional[StrictStr] = Field(default=None, description="installedVersion is the version the cluster runs.", alias="installedVersion")
    latest_version: Optional[StrictStr] = Field(default=None, description="latestVersion is the newest version the provider lists for the cluster's Kubernetes version.", alias="latestVersion")
    message: Optional[StrictStr] = Field(default=None, description="message is what to do about the version, or why it could not be read.")
    name: Optional[StrictStr] = Field(default=None, description="name is the add-on's name as the cloud provider names it, such as `vpc-cni`.")
    status: Optional[ManagedAddonVersionStatus] = Field(default=None, description="status is how the installed version stands against the versions the provider lists. It is also `UpdateAvailable` when the version is current and an update changes a setting in the add-on's configuration, which `message` names.")
    update_effect: Optional[StrictStr] = Field(default=None, description="updateEffect is what an update does to the running cluster.", alias="updateEffect")
    updates_to: Optional[StrictStr] = Field(default=None, description="updatesTo is the version an update moves the add-on to. Omitted when an update would not move it.", alias="updatesTo")
    __properties: ClassVar[List[str]] = ["defaultVersion", "health", "installedVersion", "latestVersion", "message", "name", "status", "updateEffect", "updatesTo"]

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
        """Create an instance of ClusterManagedAddon from a JSON string"""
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
        """Create an instance of ClusterManagedAddon from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "defaultVersion": obj.get("defaultVersion"),
            "health": obj.get("health"),
            "installedVersion": obj.get("installedVersion"),
            "latestVersion": obj.get("latestVersion"),
            "message": obj.get("message"),
            "name": obj.get("name"),
            "status": obj.get("status"),
            "updateEffect": obj.get("updateEffect"),
            "updatesTo": obj.get("updatesTo")
        })
        return _obj


