# ProviderStep


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**activity** | **str** | What the provider is doing now, in its own words, such as ControlPlane (AWS::EKS::Cluster) CREATE_IN_PROGRESS. | [optional] 
**estimated_seconds** | **int** | How many seconds the step usually takes, an estimate; it can run longer. Omitted when not known. | [optional] 
**started_at** | **datetime** | When the provider began the step. Omitted when not known. | [optional] 

## Example

```python
from astropulse._generated.models.provider_step import ProviderStep

# TODO update the JSON string below
json = "{}"
# create an instance of ProviderStep from a JSON string
provider_step_instance = ProviderStep.from_json(json)
# print the JSON string representation of the object
print(ProviderStep.to_json())

# convert the object into a dict
provider_step_dict = provider_step_instance.to_dict()
# create an instance of ProviderStep from a dict
provider_step_from_dict = ProviderStep.from_dict(provider_step_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


