# HuggingFaceIntegration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connected** | **bool** | connected is true exactly when state is &#x60;Connected&#x60;. | [optional] 
**connected_by** | **str** | connectedBy is the user who connected the current credential. Admins only. | [optional] 
**connected_by_display** | **str** | connectedByDisplay names that user, by name and email; omitted when unknown. Admins only. | [optional] 
**message** | **str** | message says what to do when the state needs action, or what a connect stored without checking it; omitted otherwise. | [optional] 
**state** | [**IntegrationState**](IntegrationState.md) | state is how the organization&#39;s integration stands. An integration that can&#39;t be read is used by nothing until it is revoked and connected again. | [optional] 
**token_fingerprint** | **str** | The last four characters of the stored token; omitted when not connected and for callers who are not organization admins. | [optional] 
**updated_at** | **datetime** | updatedAt is when the integration was last connected or its credential replaced (RFC 3339); omitted when not connected. | [optional] 
**verified_at** | **datetime** | When Hugging Face last accepted the token (RFC 3339). A token is stored only after Hugging Face accepts it. | [optional] 

## Example

```python
from astropulse._generated.models.hugging_face_integration import HuggingFaceIntegration

# TODO update the JSON string below
json = "{}"
# create an instance of HuggingFaceIntegration from a JSON string
hugging_face_integration_instance = HuggingFaceIntegration.from_json(json)
# print the JSON string representation of the object
print(HuggingFaceIntegration.to_json())

# convert the object into a dict
hugging_face_integration_dict = hugging_face_integration_instance.to_dict()
# create an instance of HuggingFaceIntegration from a dict
hugging_face_integration_from_dict = HuggingFaceIntegration.from_dict(hugging_face_integration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


