# ClusterCostPart


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group** | [**ClusterCostGroup**](ClusterCostGroup.md) | The part of the cluster. | [optional] 
**hourly_max** | **str** | The part per hour at the maximum node counts, in the total&#39;s currency. | [optional] 
**hourly_min** | **str** | The part per hour at the minimum node counts, in the total&#39;s currency. | [optional] 
**monthly_max** | **str** | The part per month at the maximum node counts, in the total&#39;s currency. | [optional] 
**monthly_min** | **str** | The part per month at the minimum node counts, in the total&#39;s currency. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_cost_part import ClusterCostPart

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterCostPart from a JSON string
cluster_cost_part_instance = ClusterCostPart.from_json(json)
# print the JSON string representation of the object
print(ClusterCostPart.to_json())

# convert the object into a dict
cluster_cost_part_dict = cluster_cost_part_instance.to_dict()
# create an instance of ClusterCostPart from a dict
cluster_cost_part_from_dict = ClusterCostPart.from_dict(cluster_cost_part_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


