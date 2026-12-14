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
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterUpgradeOffer(BaseModel):
    """
    ClusterUpgradeOffer
    """ # noqa: E501
    available: Optional[StrictBool] = Field(default=None, description="True when the cluster can be upgraded to nextVersion.")
    extended_support_ends_at: Optional[date] = Field(default=None, description="The date the provider ends extended support of the cluster's version. Omitted when the provider publishes none.", alias="extendedSupportEndsAt")
    forced_upgrade_at: Optional[date] = Field(default=None, description="The date the cloud provider starts upgrading the cluster itself if it still runs its version. Omitted when the provider does not upgrade clusters itself or publishes no date.", alias="forcedUpgradeAt")
    forced_upgrade_version: Optional[StrictStr] = Field(default=None, description="The Kubernetes minor version the cloud provider's own upgrade moves the cluster to, such as \"1.37\". Present with forcedUpgradeAt.", alias="forcedUpgradeVersion")
    in_extended_support: Optional[StrictBool] = Field(default=None, description="True when the cluster's version is past standard support and in the provider's extended support.", alias="inExtendedSupport")
    label: Optional[StrictStr] = Field(default=None, description="A few words for a list cell, such as \"1.37 available\".")
    latest_version: Optional[StrictStr] = Field(default=None, description="The newest Kubernetes version AstroPulse supports for this cluster.", alias="latestVersion")
    message: Optional[StrictStr] = Field(default=None, description="Explains the offer in one or two sentences, such as \"Kubernetes 1.37 is available; 1.38 is 2 upgrades away.\"")
    next_version: Optional[StrictStr] = Field(default=None, description="The version the next upgrade moves the cluster to, one minor version at a time.", alias="nextVersion")
    standard_support_ends_at: Optional[date] = Field(default=None, description="The date the provider ends standard support of the cluster's version. Omitted when the provider publishes none.", alias="standardSupportEndsAt")
    steps_to_latest: Optional[StrictInt] = Field(default=None, description="How many upgrades, one minor version each, reach latestVersion.", alias="stepsToLatest")
    support_ending: Optional[StrictBool] = Field(default=None, description="True when standard support of the cluster's version ends within 90 days or has ended.", alias="supportEnding")
    support_message: Optional[StrictStr] = Field(default=None, description="Says when support ends, in one sentence. Present when supportEnding is true.", alias="supportMessage")
    __properties: ClassVar[List[str]] = ["available", "extendedSupportEndsAt", "forcedUpgradeAt", "forcedUpgradeVersion", "inExtendedSupport", "label", "latestVersion", "message", "nextVersion", "standardSupportEndsAt", "stepsToLatest", "supportEnding", "supportMessage"]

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
        """Create an instance of ClusterUpgradeOffer from a JSON string"""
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
        """Create an instance of ClusterUpgradeOffer from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "available": obj.get("available"),
            "extendedSupportEndsAt": obj.get("extendedSupportEndsAt"),
            "forcedUpgradeAt": obj.get("forcedUpgradeAt"),
            "forcedUpgradeVersion": obj.get("forcedUpgradeVersion"),
            "inExtendedSupport": obj.get("inExtendedSupport"),
            "label": obj.get("label"),
            "latestVersion": obj.get("latestVersion"),
            "message": obj.get("message"),
            "nextVersion": obj.get("nextVersion"),
            "standardSupportEndsAt": obj.get("standardSupportEndsAt"),
            "stepsToLatest": obj.get("stepsToLatest"),
            "supportEnding": obj.get("supportEnding"),
            "supportMessage": obj.get("supportMessage")
        })
        return _obj


