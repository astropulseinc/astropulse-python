# AuditDayIntegrity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | date is the UTC day, as YYYY-MM-DD. | [optional] 
**event_count** | **int** | eventCount is how many events are stored for the day. | [optional] 
**findings** | [**List[AuditChainFinding]**](AuditChainFinding.md) | findings are the events the check found wrong, in order; empty when each event links to the one before it. | [optional] 
**last_hash** | **str** | lastHash is the SHA-256 of the day&#39;s last stored event, as &#x60;sha256:&#x60; and the hex digest. For a day that has ended, a later check that reports a different hash shows that events were added to or removed from the end of the day. | [optional] 

## Example

```python
from astropulse._generated.models.audit_day_integrity import AuditDayIntegrity

# TODO update the JSON string below
json = "{}"
# create an instance of AuditDayIntegrity from a JSON string
audit_day_integrity_instance = AuditDayIntegrity.from_json(json)
# print the JSON string representation of the object
print(AuditDayIntegrity.to_json())

# convert the object into a dict
audit_day_integrity_dict = audit_day_integrity_instance.to_dict()
# create an instance of AuditDayIntegrity from a dict
audit_day_integrity_from_dict = AuditDayIntegrity.from_dict(audit_day_integrity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


