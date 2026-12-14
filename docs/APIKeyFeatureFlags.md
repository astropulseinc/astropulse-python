# APIKeyFeatureFlags


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deploy_preview_access** | **bool** | deployPreviewAccess is true when the organization can use the Prompt to Production preview. False by default. | [optional] 
**nova_chat_enabled** | **bool** | novaChatEnabled is true when every member of the organization can use Nova chat. False by default. | [optional] 

## Example

```python
from astropulse._generated.models.api_key_feature_flags import APIKeyFeatureFlags

# TODO update the JSON string below
json = "{}"
# create an instance of APIKeyFeatureFlags from a JSON string
api_key_feature_flags_instance = APIKeyFeatureFlags.from_json(json)
# print the JSON string representation of the object
print(APIKeyFeatureFlags.to_json())

# convert the object into a dict
api_key_feature_flags_dict = api_key_feature_flags_instance.to_dict()
# create an instance of APIKeyFeatureFlags from a dict
api_key_feature_flags_from_dict = APIKeyFeatureFlags.from_dict(api_key_feature_flags_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


