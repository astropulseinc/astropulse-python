# MLflowIntegrationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**MLflowIntegration**](MLflowIntegration.md) | data is the organization&#39;s MLflow integration: whether it is connected, and to which tracking server. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.m_lflow_integration_response import MLflowIntegrationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of MLflowIntegrationResponse from a JSON string
m_lflow_integration_response_instance = MLflowIntegrationResponse.from_json(json)
# print the JSON string representation of the object
print(MLflowIntegrationResponse.to_json())

# convert the object into a dict
m_lflow_integration_response_dict = m_lflow_integration_response_instance.to_dict()
# create an instance of MLflowIntegrationResponse from a dict
m_lflow_integration_response_from_dict = MLflowIntegrationResponse.from_dict(m_lflow_integration_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


