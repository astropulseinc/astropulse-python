# SelfHostedConnectionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**SelfHostedConnection**](SelfHostedConnection.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.self_hosted_connection_response import SelfHostedConnectionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SelfHostedConnectionResponse from a JSON string
self_hosted_connection_response_instance = SelfHostedConnectionResponse.from_json(json)
# print the JSON string representation of the object
print(SelfHostedConnectionResponse.to_json())

# convert the object into a dict
self_hosted_connection_response_dict = self_hosted_connection_response_instance.to_dict()
# create an instance of SelfHostedConnectionResponse from a dict
self_hosted_connection_response_from_dict = SelfHostedConnectionResponse.from_dict(self_hosted_connection_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


