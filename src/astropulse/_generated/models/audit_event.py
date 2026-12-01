# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.audit_action import AuditAction
from astropulse._generated.models.audit_actor_type import AuditActorType
from astropulse._generated.models.audit_detail_item import AuditDetailItem
from astropulse._generated.models.audit_event_type import AuditEventType
from astropulse._generated.models.audit_network import AuditNetwork
from astropulse._generated.models.audit_service_account import AuditServiceAccount
from astropulse._generated.models.audit_source import AuditSource
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class AuditEvent(BaseModel):
    """
    AuditEvent
    """ # noqa: E501
    action: Optional[AuditAction] = Field(default=None, description="action is what was done to the resource, or for a dry run what was checked.")
    actor_type: Optional[AuditActorType] = Field(default=None, description="actorType is how the actor signed in; omitted when none was recorded.", alias="actorType")
    api_key_id: Optional[StrictStr] = Field(default=None, description="apiKeyId is the ID of the API key the actor used; omitted when none was used.", alias="apiKeyId")
    detail_items: Optional[List[AuditDetailItem]] = Field(default=None, description="detailItems are the details as a person reads them, each with a label and its value in words, sorted by label. Details with no value are left out.", alias="detailItems")
    details: Optional[Dict[str, Any]] = Field(default=None, description="details are the event's own facts as recorded, keyed by name; omitted when it has none.")
    dry_run: Optional[StrictBool] = Field(default=None, description="dryRun is true when the request only checked the action and changed nothing.", alias="dryRun")
    event_type: Optional[AuditEventType] = Field(default=None, description="eventType is the kind of resource the event is about, such as `Cluster` or `Addon`; `Request` when the request named none.", alias="eventType")
    id: Optional[StrictStr] = Field(default=None, description="id is the audit event's unique identifier.")
    ip_address: Optional[StrictStr] = Field(default=None, description="ipAddress is the address of the person who acted; empty when the request reached the API through a hop inside AstroPulse (`network` is `Internal`).", alias="ipAddress")
    method: Optional[StrictStr] = Field(default=None, description="method is the HTTP method of the request, such as `POST` or `DELETE`; omitted when none was recorded.")
    network: Optional[AuditNetwork] = Field(default=None, description="network is whether the request came from outside AstroPulse or through a hop inside it; omitted on events recorded before it was.")
    org_id: Optional[StrictStr] = Field(default=None, description="orgId is the ID of the organization the event occurred in.", alias="orgId")
    reason: Optional[StrictStr] = Field(default=None, description="reason is the message a failed action answered with; omitted when the action succeeded or no message was recorded.")
    request_id: Optional[StrictStr] = Field(default=None, description="requestId is the ID of the request that performed the action, to match it with other records of that request.", alias="requestId")
    resource: Optional[AuditEventType] = Field(default=None, description="resource is the kind of resource acted upon, the same as `eventType`.")
    resource_id: Optional[StrictStr] = Field(default=None, description="resourceId names the resource after the resources it belongs to, such as `prod-01/nginx-ingress` for an add-on of cluster `prod-01`.", alias="resourceId")
    resource_ids: Optional[Dict[str, StrictStr]] = Field(default=None, description="resourceIds are the route's parameters and their values, such as `appName` and `clusterName`; omitted when the route has none.", alias="resourceIds")
    resource_name: Optional[StrictStr] = Field(default=None, description="resourceName is the resource's name, such as a cluster, application or API key name; omitted when the event did not record one.", alias="resourceName")
    route: Optional[StrictStr] = Field(default=None, description="route is the API route of the request with its parameters named, such as `/api/v1/applications/:appName`; omitted when none was recorded.")
    service_account: Optional[AuditServiceAccount] = Field(default=None, description="serviceAccount is the service account that performed the action with its own API key; `userId` and `userProfile` are then empty. Omitted when a person acted.", alias="serviceAccount")
    source: Optional[AuditSource] = Field(default=None, description="source is the channel the action came through; omitted when none was recorded.")
    status_code: Optional[StrictInt] = Field(default=None, description="statusCode is the HTTP status the action answered with; 0 when none was recorded.", alias="statusCode")
    success: Optional[StrictBool] = Field(default=None, description="success is true when the action succeeded.")
    summary: Optional[StrictStr] = Field(default=None, description="summary is one readable line describing the event, such as \"Started upgrading cluster prod-01 to 1.31\". It never contains the actor's name, email or IP address.")
    timestamp: Optional[datetime] = Field(default=None, description="timestamp is when the event occurred.")
    user_agent: Optional[StrictStr] = Field(default=None, description="userAgent is the user agent of the client that performed the action; omitted when none was recorded.", alias="userAgent")
    user_id: Optional[StrictStr] = Field(default=None, description="userId is the ID of the person who performed the action; empty when a service account acted (see `serviceAccount`).", alias="userId")
    user_profile: Optional[Dict[str, Any]] = Field(default=None, description="userProfile is the person who acted, as they were when they acted: their `name`, `email` and `roles`. It is empty when a service account acted.", alias="userProfile")
    __properties: ClassVar[List[str]] = ["action", "actorType", "apiKeyId", "detailItems", "details", "dryRun", "eventType", "id", "ipAddress", "method", "network", "orgId", "reason", "requestId", "resource", "resourceId", "resourceIds", "resourceName", "route", "serviceAccount", "source", "statusCode", "success", "summary", "timestamp", "userAgent", "userId", "userProfile"]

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
        """Create an instance of AuditEvent from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in detail_items (list)
        _items = []
        if self.detail_items:
            for _item_detail_items in self.detail_items:
                if _item_detail_items:
                    _items.append(_item_detail_items.to_dict())
            _dict['detailItems'] = _items
        # override the default output from pydantic by calling `to_dict()` of service_account
        if self.service_account:
            _dict['serviceAccount'] = self.service_account.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of AuditEvent from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "action": obj.get("action"),
            "actorType": obj.get("actorType"),
            "apiKeyId": obj.get("apiKeyId"),
            "detailItems": [AuditDetailItem.from_dict(_item) for _item in obj["detailItems"]] if obj.get("detailItems") is not None else None,
            "details": obj.get("details"),
            "dryRun": obj.get("dryRun"),
            "eventType": obj.get("eventType"),
            "id": obj.get("id"),
            "ipAddress": obj.get("ipAddress"),
            "method": obj.get("method"),
            "network": obj.get("network"),
            "orgId": obj.get("orgId"),
            "reason": obj.get("reason"),
            "requestId": obj.get("requestId"),
            "resource": obj.get("resource"),
            "resourceId": obj.get("resourceId"),
            "resourceIds": obj.get("resourceIds"),
            "resourceName": obj.get("resourceName"),
            "route": obj.get("route"),
            "serviceAccount": AuditServiceAccount.from_dict(obj["serviceAccount"]) if obj.get("serviceAccount") is not None else None,
            "source": obj.get("source"),
            "statusCode": obj.get("statusCode"),
            "success": obj.get("success"),
            "summary": obj.get("summary"),
            "timestamp": obj.get("timestamp"),
            "userAgent": obj.get("userAgent"),
            "userId": obj.get("userId"),
            "userProfile": obj.get("userProfile")
        })
        return _obj


