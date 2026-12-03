# SwitchOrgRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**org_id** | **str** | orgId is the organization to make active. | 

## Example

```python
from astropulse._generated.models.switch_org_request import SwitchOrgRequest

# TODO update the JSON string below
json = "{}"
# create an instance of SwitchOrgRequest from a JSON string
switch_org_request_instance = SwitchOrgRequest.from_json(json)
# print the JSON string representation of the object
print(SwitchOrgRequest.to_json())

# convert the object into a dict
switch_org_request_dict = switch_org_request_instance.to_dict()
# create an instance of SwitchOrgRequest from a dict
switch_org_request_from_dict = SwitchOrgRequest.from_dict(switch_org_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


