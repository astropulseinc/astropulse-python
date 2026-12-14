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
from astropulse._generated.models.notification_channel_type import NotificationChannelType
from astropulse._generated.models.notification_integration_config import NotificationIntegrationConfig
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class NotificationIntegration(BaseModel):
    """
    NotificationIntegration
    """ # noqa: E501
    channel: Optional[NotificationChannelType] = Field(default=None, description="channel is the channel notifications are delivered through.")
    config: Optional[NotificationIntegrationConfig] = Field(default=None, description="config is the channel's delivery settings; absent until the channel is configured.")
    created_at: Optional[StrictStr] = Field(default=None, description="createdAt is when the integration was first configured.", alias="createdAt")
    enabled: Optional[StrictBool] = Field(default=None, description="enabled reports whether notifications are delivered through this channel.")
    id: Optional[StrictStr] = Field(default=None, description="id is the identifier of the integration.")
    org_id: Optional[StrictStr] = Field(default=None, description="orgId is the organization the integration belongs to.", alias="orgId")
    updated_at: Optional[StrictStr] = Field(default=None, description="updatedAt is when the integration was last changed.", alias="updatedAt")
    __properties: ClassVar[List[str]] = ["channel", "config", "createdAt", "enabled", "id", "orgId", "updatedAt"]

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
        """Create an instance of NotificationIntegration from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of config
        if self.config:
            _dict['config'] = self.config.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of NotificationIntegration from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "channel": obj.get("channel"),
            "config": NotificationIntegrationConfig.from_dict(obj["config"]) if obj.get("config") is not None else None,
            "createdAt": obj.get("createdAt"),
            "enabled": obj.get("enabled"),
            "id": obj.get("id"),
            "orgId": obj.get("orgId"),
            "updatedAt": obj.get("updatedAt")
        })
        return _obj


