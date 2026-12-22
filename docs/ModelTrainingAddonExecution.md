# ModelTrainingAddonExecution


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**step_resources** | [**ModelTrainingStepResources**](ModelTrainingStepResources.md) | stepResources is the CPU and memory each step before or after the nodes gets. Left out, every setting&#39;s default. | [optional] 
**step_retries** | **int** | stepRetries is how many times a failed step before the nodes, such as a download or the code checkout, is tried again before the run fails, from 0 to 10. Left out, 2. | [optional] [default to 2]
**step_timeout** | **str** | stepTimeout is how long one try of a step before or after the nodes, such as a download, the code checkout or the publish of the model, may run before it is stopped and, within &#x60;stepRetries&#x60;, tried again, such as 6h, from 10m to 24h. Left out, 6h: room to download or publish a model of several hundred GiB from a slow source, while a step that hangs gives back the run&#39;s GPU nodes within hours instead of at the run&#39;s own deadline. | [optional] [default to '6h']
**termination_grace_period** | **str** | terminationGracePeriod is how long a run&#39;s node has to save a checkpoint once it is told to stop, by a preemption, a reclaimed node or a restart, before it is killed, such as 2m, from 1s to 1h. Left out, 2m. | [optional] [default to '2m']

## Example

```python
from astropulse._generated.models.model_training_addon_execution import ModelTrainingAddonExecution

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonExecution from a JSON string
model_training_addon_execution_instance = ModelTrainingAddonExecution.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonExecution.to_json())

# convert the object into a dict
model_training_addon_execution_dict = model_training_addon_execution_instance.to_dict()
# create an instance of ModelTrainingAddonExecution from a dict
model_training_addon_execution_from_dict = ModelTrainingAddonExecution.from_dict(model_training_addon_execution_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


