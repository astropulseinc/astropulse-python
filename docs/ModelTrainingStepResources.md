# ModelTrainingStepResources


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cpu** | **str** | cpu is the CPU each step is given, as a Kubernetes quantity such as 250m; a step may use more when the node has it idle. Left out, 250m: a download or a copy waits on the network, not the CPU. | [optional] [default to '250m']
**memory** | **str** | memory is the memory each step is given, as a Kubernetes quantity such as 512Mi. Left out, 512Mi: what a download or a copy holds at once with the platform&#39;s parallel reads. | [optional] [default to '512Mi']
**memory_limit** | **str** | memoryLimit is the most memory a step may use before it is stopped, as a Kubernetes quantity such as 4Gi, at least &#x60;memory&#x60;. Left out, 4Gi: room for a bucket copy of 8 files over 16 streams each, or a Hugging Face download, with several times their usual peak to spare. | [optional] [default to '4Gi']

## Example

```python
from astropulse._generated.models.model_training_step_resources import ModelTrainingStepResources

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingStepResources from a JSON string
model_training_step_resources_instance = ModelTrainingStepResources.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingStepResources.to_json())

# convert the object into a dict
model_training_step_resources_dict = model_training_step_resources_instance.to_dict()
# create an instance of ModelTrainingStepResources from a dict
model_training_step_resources_from_dict = ModelTrainingStepResources.from_dict(model_training_step_resources_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


