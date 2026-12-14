# HuggingFaceIntegrationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**HuggingFaceIntegration**](HuggingFaceIntegration.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.hugging_face_integration_response import HuggingFaceIntegrationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of HuggingFaceIntegrationResponse from a JSON string
hugging_face_integration_response_instance = HuggingFaceIntegrationResponse.from_json(json)
# print the JSON string representation of the object
print(HuggingFaceIntegrationResponse.to_json())

# convert the object into a dict
hugging_face_integration_response_dict = hugging_face_integration_response_instance.to_dict()
# create an instance of HuggingFaceIntegrationResponse from a dict
hugging_face_integration_response_from_dict = HuggingFaceIntegrationResponse.from_dict(hugging_face_integration_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


