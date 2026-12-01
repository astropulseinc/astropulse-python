# CurrentOrganizationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**CurrentOrganization**](CurrentOrganization.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.current_organization_response import CurrentOrganizationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CurrentOrganizationResponse from a JSON string
current_organization_response_instance = CurrentOrganizationResponse.from_json(json)
# print the JSON string representation of the object
print(CurrentOrganizationResponse.to_json())

# convert the object into a dict
current_organization_response_dict = current_organization_response_instance.to_dict()
# create an instance of CurrentOrganizationResponse from a dict
current_organization_response_from_dict = CurrentOrganizationResponse.from_dict(current_organization_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


