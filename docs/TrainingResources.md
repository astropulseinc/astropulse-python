# TrainingResources


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | [**TrainingAccelerator**](TrainingAccelerator.md) | accelerator is the accelerator each node of the run needs. Omitted, the run takes no GPU. | [optional] 
**cpu** | **str** | cpu is each node&#39;s CPU, as a Kubernetes quantity such as &#x60;8&#x60; or &#x60;500m&#x60;. Omitted, the training runtime&#39;s own. | [optional] 
**memory** | **str** | memory is each node&#39;s memory, as a Kubernetes quantity such as &#x60;64Gi&#x60;. Omitted, the training runtime&#39;s own. | [optional] 
**node_count** | **int** | nodeCount is how many nodes the run spans, from 1 to 1024. Omitted, 1. | [optional] [default to 1]

## Example

```python
from astropulse._generated.models.training_resources import TrainingResources

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingResources from a JSON string
training_resources_instance = TrainingResources.from_json(json)
# print the JSON string representation of the object
print(TrainingResources.to_json())

# convert the object into a dict
training_resources_dict = training_resources_instance.to_dict()
# create an instance of TrainingResources from a dict
training_resources_from_dict = TrainingResources.from_dict(training_resources_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


