# OrgFeatureFlags


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deploy_preview_access** | **bool** | deployPreviewAccess is true when the organization can use the Prompt to Production preview. False by default. | [optional] 
**nova_chat_enabled** | **bool** | novaChatEnabled is true when every member of the organization can use Nova chat. False by default. | [optional] 

## Example

```python
from astropulse._generated.models.org_feature_flags import OrgFeatureFlags

# TODO update the JSON string below
json = "{}"
# create an instance of OrgFeatureFlags from a JSON string
org_feature_flags_instance = OrgFeatureFlags.from_json(json)
# print the JSON string representation of the object
print(OrgFeatureFlags.to_json())

# convert the object into a dict
org_feature_flags_dict = org_feature_flags_instance.to_dict()
# create an instance of OrgFeatureFlags from a dict
org_feature_flags_from_dict = OrgFeatureFlags.from_dict(org_feature_flags_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


