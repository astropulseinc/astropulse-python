# WorkloadQueueingGangScheduling


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | Turns all-or-nothing starts on. Left out, off: a training run&#39;s steps start one after another, so its pods are never all ready at once and every run would be stopped and queued again at each timeout. | [optional] 
**timeout** | **str** | How long all pods of a started workload have to become ready, such as 10m. Left out, it is 10m. | [optional] [default to '10m']

## Example

```python
from astropulse._generated.models.workload_queueing_gang_scheduling import WorkloadQueueingGangScheduling

# TODO update the JSON string below
json = "{}"
# create an instance of WorkloadQueueingGangScheduling from a JSON string
workload_queueing_gang_scheduling_instance = WorkloadQueueingGangScheduling.from_json(json)
# print the JSON string representation of the object
print(WorkloadQueueingGangScheduling.to_json())

# convert the object into a dict
workload_queueing_gang_scheduling_dict = workload_queueing_gang_scheduling_instance.to_dict()
# create an instance of WorkloadQueueingGangScheduling from a dict
workload_queueing_gang_scheduling_from_dict = WorkloadQueueingGangScheduling.from_dict(workload_queueing_gang_scheduling_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


