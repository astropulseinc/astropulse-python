# SelfHostedCredentialStatusResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**SelfHostedCredentialStatus**](SelfHostedCredentialStatus.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.self_hosted_credential_status_response import SelfHostedCredentialStatusResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SelfHostedCredentialStatusResponse from a JSON string
self_hosted_credential_status_response_instance = SelfHostedCredentialStatusResponse.from_json(json)
# print the JSON string representation of the object
print(SelfHostedCredentialStatusResponse.to_json())

# convert the object into a dict
self_hosted_credential_status_response_dict = self_hosted_credential_status_response_instance.to_dict()
# create an instance of SelfHostedCredentialStatusResponse from a dict
self_hosted_credential_status_response_from_dict = SelfHostedCredentialStatusResponse.from_dict(self_hosted_credential_status_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


