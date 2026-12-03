# AuditServiceAccount


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | id is the service account&#39;s unique identifier. | [optional] 
**name** | **str** | name is the service account&#39;s name when it acted; omitted when none was recorded. | [optional] 

## Example

```python
from astropulse._generated.models.audit_service_account import AuditServiceAccount

# TODO update the JSON string below
json = "{}"
# create an instance of AuditServiceAccount from a JSON string
audit_service_account_instance = AuditServiceAccount.from_json(json)
# print the JSON string representation of the object
print(AuditServiceAccount.to_json())

# convert the object into a dict
audit_service_account_dict = audit_service_account_instance.to_dict()
# create an instance of AuditServiceAccount from a dict
audit_service_account_from_dict = AuditServiceAccount.from_dict(audit_service_account_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


