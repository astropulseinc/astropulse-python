# AuditIntegrityResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**AuditIntegrity**](AuditIntegrity.md) | data is each day checked, with any change or removal found in its stored audit events. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.audit_integrity_response import AuditIntegrityResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AuditIntegrityResponse from a JSON string
audit_integrity_response_instance = AuditIntegrityResponse.from_json(json)
# print the JSON string representation of the object
print(AuditIntegrityResponse.to_json())

# convert the object into a dict
audit_integrity_response_dict = audit_integrity_response_instance.to_dict()
# create an instance of AuditIntegrityResponse from a dict
audit_integrity_response_from_dict = AuditIntegrityResponse.from_dict(audit_integrity_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


