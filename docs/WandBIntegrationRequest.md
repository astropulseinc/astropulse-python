# WandBIntegrationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_key** | **str** | apiKey is your W&amp;B API key. | 
**base_url** | **str** | baseUrl is your W&amp;B server&#39;s https:// URL, for W&amp;B Dedicated Cloud or a self-hosted server. Left empty, W&amp;B cloud. | [optional] 
**entity** | **str** | entity is the W&amp;B team or user runs report to when a run names none. Left empty, the API key&#39;s own user. | [optional] 

## Example

```python
from astropulse._generated.models.wand_b_integration_request import WandBIntegrationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of WandBIntegrationRequest from a JSON string
wand_b_integration_request_instance = WandBIntegrationRequest.from_json(json)
# print the JSON string representation of the object
print(WandBIntegrationRequest.to_json())

# convert the object into a dict
wand_b_integration_request_dict = wand_b_integration_request_instance.to_dict()
# create an instance of WandBIntegrationRequest from a dict
wand_b_integration_request_from_dict = WandBIntegrationRequest.from_dict(wand_b_integration_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


