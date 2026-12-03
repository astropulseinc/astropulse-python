# TrainingRunPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | **str** | accelerator names the accelerators the run would hold, in words, such as &#x60;2 nodes × 8 H100&#x60;; absent for a run without one. | [optional] 
**max_duration** | **str** | maxDuration is how long the run may run before it is stopped and fails, such as 24h. | [optional] 
**resources** | [**TrainingResources**](TrainingResources.md) | resources is how many nodes the run spans and the hardware each node gets; &#x60;cpu&#x60;, &#x60;memory&#x60; and &#x60;accelerator&#x60; are absent when neither the request nor its recipe sets them, so the training runtime&#39;s own. | [optional] 
**workspace** | [**TrainingWorkspace**](TrainingWorkspace.md) | workspace is the volume the run keeps its inputs, checkpoints and output on. | [optional] 

## Example

```python
from astropulse._generated.models.training_run_plan import TrainingRunPlan

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRunPlan from a JSON string
training_run_plan_instance = TrainingRunPlan.from_json(json)
# print the JSON string representation of the object
print(TrainingRunPlan.to_json())

# convert the object into a dict
training_run_plan_dict = training_run_plan_instance.to_dict()
# create an instance of TrainingRunPlan from a dict
training_run_plan_from_dict = TrainingRunPlan.from_dict(training_run_plan_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


