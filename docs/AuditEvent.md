# AuditEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**action** | [**AuditAction**](AuditAction.md) | action is what was done to the resource, or for a dry run what was checked. | [optional] 
**actor_type** | [**AuditActorType**](AuditActorType.md) | actorType is how the actor signed in; omitted when none was recorded. | [optional] 
**api_key_id** | **str** | apiKeyId is the ID of the API key the actor used; omitted when none was used. | [optional] 
**detail_items** | [**List[AuditDetailItem]**](AuditDetailItem.md) | detailItems are the details as a person reads them, each with a label and its value in words, sorted by label. Details with no value are left out. | [optional] 
**details** | **Dict[str, object]** | details are the event&#39;s own facts as recorded, keyed by name; omitted when it has none. | [optional] 
**dry_run** | **bool** | dryRun is true when the request only checked the action and changed nothing. | [optional] 
**event_type** | [**AuditEventType**](AuditEventType.md) | eventType is the kind of resource the event is about, such as &#x60;Cluster&#x60; or &#x60;Addon&#x60;; &#x60;Request&#x60; when the request named none. | [optional] 
**id** | **str** | id is the audit event&#39;s unique identifier. | [optional] 
**ip_address** | **str** | ipAddress is the address of the person who acted; empty when the request reached the API through a hop inside AstroPulse (&#x60;network&#x60; is &#x60;Internal&#x60;). | [optional] 
**method** | **str** | method is the HTTP method of the request, such as &#x60;POST&#x60; or &#x60;DELETE&#x60;; omitted when none was recorded. | [optional] 
**network** | [**AuditNetwork**](AuditNetwork.md) | network is whether the request came from outside AstroPulse or through a hop inside it; omitted on events recorded before it was. | [optional] 
**org_id** | **str** | orgId is the ID of the organization the event occurred in. | [optional] 
**reason** | **str** | reason is the message a failed action answered with; omitted when the action succeeded or no message was recorded. | [optional] 
**request_id** | **str** | requestId is the ID of the request that performed the action, to match it with other records of that request. | [optional] 
**resource** | [**AuditEventType**](AuditEventType.md) | resource is the kind of resource acted upon, the same as &#x60;eventType&#x60;. | [optional] 
**resource_id** | **str** | resourceId names the resource after the resources it belongs to, such as &#x60;prod-01/nginx-ingress&#x60; for an add-on of cluster &#x60;prod-01&#x60;. | [optional] 
**resource_ids** | **Dict[str, str]** | resourceIds are the route&#39;s parameters and their values, such as &#x60;appName&#x60; and &#x60;clusterName&#x60;; omitted when the route has none. | [optional] 
**resource_name** | **str** | resourceName is the resource&#39;s name, such as a cluster, application or API key name; omitted when the event did not record one. | [optional] 
**route** | **str** | route is the API route of the request with its parameters named, such as &#x60;/api/v1/applications/:appName&#x60;; omitted when none was recorded. | [optional] 
**service_account** | [**AuditServiceAccount**](AuditServiceAccount.md) | serviceAccount is the service account that performed the action with its own API key; &#x60;userId&#x60; and &#x60;userProfile&#x60; are then empty. Omitted when a person acted. | [optional] 
**source** | [**AuditSource**](AuditSource.md) | source is the channel the action came through; omitted when none was recorded. | [optional] 
**status_code** | **int** | statusCode is the HTTP status the action answered with; 0 when none was recorded. | [optional] 
**success** | **bool** | success is true when the action succeeded. | [optional] 
**summary** | **str** | summary is one readable line describing the event, such as \&quot;Started upgrading cluster prod-01 to 1.31\&quot;. It never contains the actor&#39;s name, email or IP address. | [optional] 
**timestamp** | **datetime** | timestamp is when the event occurred. | [optional] 
**user_agent** | **str** | userAgent is the user agent of the client that performed the action; omitted when none was recorded. | [optional] 
**user_id** | **str** | userId is the ID of the person who performed the action; empty when a service account acted (see &#x60;serviceAccount&#x60;). | [optional] 
**user_profile** | **Dict[str, object]** | userProfile is the person who acted, as they were when they acted: their &#x60;name&#x60;, &#x60;email&#x60; and &#x60;roles&#x60;. It is empty when a service account acted. | [optional] 

## Example

```python
from astropulse._generated.models.audit_event import AuditEvent

# TODO update the JSON string below
json = "{}"
# create an instance of AuditEvent from a JSON string
audit_event_instance = AuditEvent.from_json(json)
# print the JSON string representation of the object
print(AuditEvent.to_json())

# convert the object into a dict
audit_event_dict = audit_event_instance.to_dict()
# create an instance of AuditEvent from a dict
audit_event_from_dict = AuditEvent.from_dict(audit_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


