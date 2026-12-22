# MLflowIntegration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**connected** | **bool** | connected is true exactly when state is &#x60;Connected&#x60;. | [optional] 
**connected_by** | **str** | connectedBy is the user who connected the current credential. Admins only. | [optional] 
**connected_by_display** | **str** | connectedByDisplay names that user, by name and email; omitted when unknown. Admins only. | [optional] 
**message** | **str** | message says what to do when the state needs action, or what a connect stored without checking it; omitted otherwise. | [optional] 
**state** | [**IntegrationState**](IntegrationState.md) | state is how the organization&#39;s integration stands. An integration that can&#39;t be read is used by nothing until it is revoked and connected again. | [optional] 
**token_fingerprint** | **str** | tokenFingerprint is the last four characters of the stored token; omitted when none is stored and for callers who are not organization admins. | [optional] 
**tracking_uri** | **str** | trackingUri is the URL of the tracking server runs report to; omitted when not connected. | [optional] 
**updated_at** | **datetime** | updatedAt is when the integration was last connected or its credential replaced (RFC 3339); omitted when not connected. | [optional] 

## Example

```python
from astropulse._generated.models.m_lflow_integration import MLflowIntegration

# TODO update the JSON string below
json = "{}"
# create an instance of MLflowIntegration from a JSON string
m_lflow_integration_instance = MLflowIntegration.from_json(json)
# print the JSON string representation of the object
print(MLflowIntegration.to_json())

# convert the object into a dict
m_lflow_integration_dict = m_lflow_integration_instance.to_dict()
# create an instance of MLflowIntegration from a dict
m_lflow_integration_from_dict = MLflowIntegration.from_dict(m_lflow_integration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


