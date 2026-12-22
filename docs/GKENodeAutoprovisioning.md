# GKENodeAutoprovisioning


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**gpus** | [**List[GKEGPULimit]**](GKEGPULimit.md) | The GPU types it may launch, each with the most GPUs of that type across the cluster. Omitted, it launches no GPU node, so a GPU workload needs a node pool with that GPU; GPU nodes it launches are billed while they run. | [optional] 
**max_cpu** | **int** | The most vCPUs its nodes run across the cluster; default 1000, at least 10. | [optional] 
**max_memory_gb** | **int** | The most memory, in GB, its nodes run across the cluster; default 4000, at least 40. | [optional] 

## Example

```python
from astropulse._generated.models.gke_node_autoprovisioning import GKENodeAutoprovisioning

# TODO update the JSON string below
json = "{}"
# create an instance of GKENodeAutoprovisioning from a JSON string
gke_node_autoprovisioning_instance = GKENodeAutoprovisioning.from_json(json)
# print the JSON string representation of the object
print(GKENodeAutoprovisioning.to_json())

# convert the object into a dict
gke_node_autoprovisioning_dict = gke_node_autoprovisioning_instance.to_dict()
# create an instance of GKENodeAutoprovisioning from a dict
gke_node_autoprovisioning_from_dict = GKENodeAutoprovisioning.from_dict(gke_node_autoprovisioning_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


