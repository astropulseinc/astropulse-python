# AuditIntegrity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**days** | [**List[AuditDayIntegrity]**](AuditDayIntegrity.md) | days are the days checked that have stored events, oldest first. A day with no stored events has no entry. | [optional] 
**org_id** | **str** | orgId is the organization whose events were checked. | [optional] 

## Example

```python
from astropulse._generated.models.audit_integrity import AuditIntegrity

# TODO update the JSON string below
json = "{}"
# create an instance of AuditIntegrity from a JSON string
audit_integrity_instance = AuditIntegrity.from_json(json)
# print the JSON string representation of the object
print(AuditIntegrity.to_json())

# convert the object into a dict
audit_integrity_dict = audit_integrity_instance.to_dict()
# create an instance of AuditIntegrity from a dict
audit_integrity_from_dict = AuditIntegrity.from_dict(audit_integrity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


