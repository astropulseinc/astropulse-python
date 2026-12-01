# APIKeyListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[APIKeyMetadata]**](APIKeyMetadata.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.api_key_list_response import APIKeyListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of APIKeyListResponse from a JSON string
api_key_list_response_instance = APIKeyListResponse.from_json(json)
# print the JSON string representation of the object
print(APIKeyListResponse.to_json())

# convert the object into a dict
api_key_list_response_dict = api_key_list_response_instance.to_dict()
# create an instance of APIKeyListResponse from a dict
api_key_list_response_from_dict = APIKeyListResponse.from_dict(api_key_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


