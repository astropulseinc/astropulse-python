# WandBIntegration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_key_fingerprint** | **str** | apiKeyFingerprint is the last four characters of the stored API key; omitted when not connected and for callers who are not organization admins. | [optional] 
**base_url** | **str** | baseUrl is the W&amp;B server runs report to; omitted for W&amp;B cloud. | [optional] 
**connected** | **bool** | connected is true exactly when state is &#x60;Connected&#x60;. | [optional] 
**connected_by** | **str** | connectedBy is the user who connected the current credential. Admins only. | [optional] 
**connected_by_display** | **str** | connectedByDisplay names that user, by name and email; omitted when unknown. Admins only. | [optional] 
**entity** | **str** | entity is the W&amp;B team or user runs report to when their tracking names none; omitted when not set. | [optional] 
**message** | **str** | message says what to do when the state needs action, or what a connect stored without checking it; omitted otherwise. | [optional] 
**state** | [**IntegrationState**](IntegrationState.md) | state is how the organization&#39;s integration stands. An integration that can&#39;t be read is used by nothing until it is revoked and connected again. | [optional] 
**updated_at** | **datetime** | updatedAt is when the integration was last connected or its credential replaced (RFC 3339); omitted when not connected. | [optional] 

## Example

```python
from astropulse._generated.models.wand_b_integration import WandBIntegration

# TODO update the JSON string below
json = "{}"
# create an instance of WandBIntegration from a JSON string
wand_b_integration_instance = WandBIntegration.from_json(json)
# print the JSON string representation of the object
print(WandBIntegration.to_json())

# convert the object into a dict
wand_b_integration_dict = wand_b_integration_instance.to_dict()
# create an instance of WandBIntegration from a dict
wand_b_integration_from_dict = WandBIntegration.from_dict(wand_b_integration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


