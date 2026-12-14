# WandBIntegrationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**WandBIntegration**](WandBIntegration.md) | data is the organization&#39;s Weights &amp; Biases integration: whether it is connected, and for which entity. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.wand_b_integration_response import WandBIntegrationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of WandBIntegrationResponse from a JSON string
wand_b_integration_response_instance = WandBIntegrationResponse.from_json(json)
# print the JSON string representation of the object
print(WandBIntegrationResponse.to_json())

# convert the object into a dict
wand_b_integration_response_dict = wand_b_integration_response_instance.to_dict()
# create an instance of WandBIntegrationResponse from a dict
wand_b_integration_response_from_dict = WandBIntegrationResponse.from_dict(wand_b_integration_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


