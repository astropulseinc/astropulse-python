# TrainingWorkspace


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**size** | **str** | size is the volume&#39;s size, as a Kubernetes quantity such as &#x60;100Gi&#x60;. Omitted, the recipe&#39;s, or 100Gi. | [optional] 

## Example

```python
from astropulse._generated.models.training_workspace import TrainingWorkspace

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingWorkspace from a JSON string
training_workspace_instance = TrainingWorkspace.from_json(json)
# print the JSON string representation of the object
print(TrainingWorkspace.to_json())

# convert the object into a dict
training_workspace_dict = training_workspace_instance.to_dict()
# create an instance of TrainingWorkspace from a dict
training_workspace_from_dict = TrainingWorkspace.from_dict(training_workspace_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


