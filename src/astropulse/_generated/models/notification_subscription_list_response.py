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
from astropulse._generated.models.notification_default_topic import NotificationDefaultTopic
from astropulse._generated.models.notification_subscription import NotificationSubscription
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class NotificationSubscriptionListResponse(BaseModel):
    """
    NotificationSubscriptionListResponse
    """ # noqa: E501
    data: Optional[List[NotificationSubscription]] = None
    default_on: Optional[List[NotificationDefaultTopic]] = Field(default=None, description="defaultOn is the topics on for the organization by default because it stores no subscription to them, with the channels they are delivered through; a topic leaves it once a subscription to it is stored, on or off.", alias="defaultOn")
    id: Optional[StrictStr] = Field(default=None, description="Reserved; always omitted.")
    message: Optional[StrictStr] = Field(default=None, description="A short note on the result, for a person to read, when the route has one. Do not match on it.")
    status: Optional[StrictStr] = Field(default=None, description="The request's outcome: success or error.")
    __properties: ClassVar[List[str]] = ["data", "defaultOn", "id", "message", "status"]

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
        """Create an instance of NotificationSubscriptionListResponse from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in data (list)
        _items = []
        if self.data:
            for _item_data in self.data:
                if _item_data:
                    _items.append(_item_data.to_dict())
            _dict['data'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in default_on (list)
        _items = []
        if self.default_on:
            for _item_default_on in self.default_on:
                if _item_default_on:
                    _items.append(_item_default_on.to_dict())
            _dict['defaultOn'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of NotificationSubscriptionListResponse from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "data": [NotificationSubscription.from_dict(_item) for _item in obj["data"]] if obj.get("data") is not None else None,
            "defaultOn": [NotificationDefaultTopic.from_dict(_item) for _item in obj["defaultOn"]] if obj.get("defaultOn") is not None else None,
            "id": obj.get("id"),
            "message": obj.get("message"),
            "status": obj.get("status")
        })
        return _obj


