# WorkloadQueue


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The queue&#39;s name, as the workload-queueing add-on on the target cluster declares it in &#x60;clusterQueues&#x60;; &#x60;default&#x60; when it declares none. | [optional] 

## Example

```python
from astropulse._generated.models.workload_queue import WorkloadQueue

# TODO update the JSON string below
json = "{}"
# create an instance of WorkloadQueue from a JSON string
workload_queue_instance = WorkloadQueue.from_json(json)
# print the JSON string representation of the object
print(WorkloadQueue.to_json())

# convert the object into a dict
workload_queue_dict = workload_queue_instance.to_dict()
# create an instance of WorkloadQueue from a dict
workload_queue_from_dict = WorkloadQueue.from_dict(workload_queue_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


