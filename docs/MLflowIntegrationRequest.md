# MLflowIntegrationRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | **str** | token is a token the tracking server accepts as a bearer token. Omitted, runs report without one, and a token stored before is removed: a connect replaces the whole integration. | [optional] 
**tracking_uri** | **str** | trackingUri is the MLflow tracking server&#39;s URL, as runs on your clusters reach it, with no credentials in it; an &#x60;https://&#x60; URL when &#x60;token&#x60; is set. | 

## Example

```python
from astropulse._generated.models.m_lflow_integration_request import MLflowIntegrationRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MLflowIntegrationRequest from a JSON string
m_lflow_integration_request_instance = MLflowIntegrationRequest.from_json(json)
# print the JSON string representation of the object
print(MLflowIntegrationRequest.to_json())

# convert the object into a dict
m_lflow_integration_request_dict = m_lflow_integration_request_instance.to_dict()
# create an instance of MLflowIntegrationRequest from a dict
m_lflow_integration_request_from_dict = MLflowIntegrationRequest.from_dict(m_lflow_integration_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


