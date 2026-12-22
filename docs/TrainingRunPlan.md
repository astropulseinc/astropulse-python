# TrainingRunPlan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | **str** | accelerator names the accelerators the run would hold, in words, such as &#x60;8 H100 per node&#x60; or &#x60;2 nodes, 8 H100 per node&#x60;; absent for a run without one. | [optional] 
**cost** | [**TrainingRunCost**](TrainingRunCost.md) | cost estimates what the run&#39;s nodes cost at the cloud&#39;s list price, for an hour and for the code&#39;s time limit, maxDuration. | [optional] 
**max_duration** | **str** | maxDuration is how long the run&#39;s code may run, summed across its restarts, before the run is stopped and fails, such as 24h; reading its inputs and publishing its model do not count. | [optional] 
**resources** | [**TrainingResources**](TrainingResources.md) | resources is how many nodes the run spans and the hardware each node gets: &#x60;cpu&#x60; and &#x60;memory&#x60; are the request&#39;s, else its recipe&#39;s, else a container run&#39;s default size; &#x60;accelerator&#x60; is absent for a run on CPU. | [optional] 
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


