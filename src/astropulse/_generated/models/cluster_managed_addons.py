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
from astropulse._generated.models.cluster_managed_addon import ClusterManagedAddon
from astropulse._generated.models.managed_addon_conflict_resolution import ManagedAddonConflictResolution
from astropulse._generated.models.managed_addons_state import ManagedAddonsState
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterManagedAddons(BaseModel):
    """
    ClusterManagedAddons
    """ # noqa: E501
    addons: Optional[List[ClusterManagedAddon]] = Field(default=None, description="addons lists each installed add-on.")
    conflict_resolution: Optional[ManagedAddonConflictResolution] = Field(default=None, description="conflictResolution is how an update treats a setting you changed on an add-on.", alias="conflictResolution")
    kubernetes_version: Optional[StrictStr] = Field(default=None, description="kubernetesVersion is the Kubernetes version the add-on versions are listed for.", alias="kubernetesVersion")
    message: Optional[StrictStr] = Field(default=None, description="message is why the add-ons do not apply or could not be read. Omitted when they were read.")
    read_time: Optional[StrictStr] = Field(default=None, description="readTime is when the add-ons were read from the cluster's cloud account.", alias="readTime")
    state: Optional[ManagedAddonsState] = Field(default=None, description="state says whether the add-ons were read, do not apply to this cluster, or could not be read just now.")
    __properties: ClassVar[List[str]] = ["addons", "conflictResolution", "kubernetesVersion", "message", "readTime", "state"]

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
        """Create an instance of ClusterManagedAddons from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in addons (list)
        _items = []
        if self.addons:
            for _item_addons in self.addons:
                if _item_addons:
                    _items.append(_item_addons.to_dict())
            _dict['addons'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ClusterManagedAddons from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "addons": [ClusterManagedAddon.from_dict(_item) for _item in obj["addons"]] if obj.get("addons") is not None else None,
            "conflictResolution": obj.get("conflictResolution"),
            "kubernetesVersion": obj.get("kubernetesVersion"),
            "message": obj.get("message"),
            "readTime": obj.get("readTime"),
            "state": obj.get("state")
        })
        return _obj


