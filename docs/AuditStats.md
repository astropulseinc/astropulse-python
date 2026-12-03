# AuditStats


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**events_by_action** | **Dict[str, int]** | eventsByAction is the number of events per action, keyed by the action, such as &#x60;Create&#x60;. | [optional] 
**events_by_type** | **Dict[str, int]** | eventsByType is the number of events per event type, keyed by the event type, such as &#x60;Cluster&#x60;. | [optional] 
**org_id** | **str** | orgId is the ID of the organization these statistics are for. | [optional] 
**period** | **str** | period is the period counted up to now, &#x60;7d&#x60;, &#x60;30d&#x60; or &#x60;90d&#x60;; empty when the request gave its own start or end date. | [optional] 
**top_users** | [**List[UserEventCount]**](UserEventCount.md) | topUsers are the ten actors, people or service accounts, with the most events, most first. | [optional] 
**total_events** | **int** | totalEvents is the number of audit events in the period. | [optional] 

## Example

```python
from astropulse._generated.models.audit_stats import AuditStats

# TODO update the JSON string below
json = "{}"
# create an instance of AuditStats from a JSON string
audit_stats_instance = AuditStats.from_json(json)
# print the JSON string representation of the object
print(AuditStats.to_json())

# convert the object into a dict
audit_stats_dict = audit_stats_instance.to_dict()
# create an instance of AuditStats from a dict
audit_stats_from_dict = AuditStats.from_dict(audit_stats_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


