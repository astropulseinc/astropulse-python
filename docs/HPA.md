# HPA


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cpu_utilization_percentage** | **int** | cpuUtilizationPercentage is the CPU use, as a percentage from 20 to 100, that the replica count is scaled to hold. | 
**enabled** | **bool** | enabled is true to scale the replica count with load. | 
**max_replicas** | **int** | maxReplicas is the most replicas, at least minReplicas. | 
**memory_utilization_percentage** | **int** | memoryUtilizationPercentage is the memory use, as a percentage from 20 to 100, that the replica count is scaled to hold. | 
**min_replicas** | **int** | minReplicas is the fewest replicas, at least 1. | 

## Example

```python
from astropulse._generated.models.hpa import HPA

# TODO update the JSON string below
json = "{}"
# create an instance of HPA from a JSON string
hpa_instance = HPA.from_json(json)
# print the JSON string representation of the object
print(HPA.to_json())

# convert the object into a dict
hpa_dict = hpa_instance.to_dict()
# create an instance of HPA from a dict
hpa_from_dict = HPA.from_dict(hpa_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


