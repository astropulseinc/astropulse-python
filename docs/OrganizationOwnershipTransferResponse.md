# OrganizationOwnershipTransferResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**OrganizationOwnershipTransfer**](OrganizationOwnershipTransfer.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.organization_ownership_transfer_response import OrganizationOwnershipTransferResponse

# TODO update the JSON string below
json = "{}"
# create an instance of OrganizationOwnershipTransferResponse from a JSON string
organization_ownership_transfer_response_instance = OrganizationOwnershipTransferResponse.from_json(json)
# print the JSON string representation of the object
print(OrganizationOwnershipTransferResponse.to_json())

# convert the object into a dict
organization_ownership_transfer_response_dict = organization_ownership_transfer_response_instance.to_dict()
# create an instance of OrganizationOwnershipTransferResponse from a dict
organization_ownership_transfer_response_from_dict = OrganizationOwnershipTransferResponse.from_dict(organization_ownership_transfer_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


