# PricingDataResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**PricingData**](PricingData.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.pricing_data_response import PricingDataResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PricingDataResponse from a JSON string
pricing_data_response_instance = PricingDataResponse.from_json(json)
# print the JSON string representation of the object
print(PricingDataResponse.to_json())

# convert the object into a dict
pricing_data_response_dict = pricing_data_response_instance.to_dict()
# create an instance of PricingDataResponse from a dict
pricing_data_response_from_dict = PricingDataResponse.from_dict(pricing_data_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


