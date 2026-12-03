# OrganizationMemberResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**OrganizationMember**](OrganizationMember.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.organization_member_response import OrganizationMemberResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OrganizationMemberResponse from a JSON string
organization_member_response_instance = OrganizationMemberResponse.from_json(json)
# print the JSON string representation of the object
print(OrganizationMemberResponse.to_json())

# convert the object into a dict
organization_member_response_dict = organization_member_response_instance.to_dict()
# create an instance of OrganizationMemberResponse from a dict
organization_member_response_from_dict = OrganizationMemberResponse.from_dict(organization_member_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


