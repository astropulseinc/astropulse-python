# AuditChainFinding


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | [**AuditChainFindingKind**](AuditChainFindingKind.md) | kind is what is wrong with the event. | [optional] 
**line** | **int** | line is the event&#39;s position in its day, counting from 1. | [optional] 

## Example

```python
from astropulse._generated.models.audit_chain_finding import AuditChainFinding

# TODO update the JSON string below
json = "{}"
# create an instance of AuditChainFinding from a JSON string
audit_chain_finding_instance = AuditChainFinding.from_json(json)
# print the JSON string representation of the object
print(AuditChainFinding.to_json())

# convert the object into a dict
audit_chain_finding_dict = audit_chain_finding_instance.to_dict()
# create an instance of AuditChainFinding from a dict
audit_chain_finding_from_dict = AuditChainFinding.from_dict(audit_chain_finding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


