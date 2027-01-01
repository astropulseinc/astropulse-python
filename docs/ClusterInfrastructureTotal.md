# ClusterInfrastructureTotal


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**breakdown** | [**List[ClusterCostPart]**](ClusterCostPart.md) | The total by part of the cluster, in the order to show them. The parts add up to the total; one with no price is absent. | [optional] 
**currency** | **str** | The ISO 4217 code for the total: your price sheet&#39;s currency when you send one. | [optional] 
**excluded** | [**List[ClusterInfrastructureExcluded]**](ClusterInfrastructureExcluded.md) | What is left out of the total, and why. | [optional] 
**hourly_max** | **str** | The total per hour at the maximum node counts, in &#x60;currency&#x60;. | [optional] 
**hourly_min** | **str** | The total per hour at the minimum node counts, in &#x60;currency&#x60;. | [optional] 
**monthly_max** | **str** | The total per month at the maximum node counts, in &#x60;currency&#x60;, at 730 hours a month. | [optional] 
**monthly_min** | **str** | The total per month at the minimum node counts, in &#x60;currency&#x60;, at 730 hours a month. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_infrastructure_total import ClusterInfrastructureTotal

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterInfrastructureTotal from a JSON string
cluster_infrastructure_total_instance = ClusterInfrastructureTotal.from_json(json)
# print the JSON string representation of the object
print(ClusterInfrastructureTotal.to_json())

# convert the object into a dict
cluster_infrastructure_total_dict = cluster_infrastructure_total_instance.to_dict()
# create an instance of ClusterInfrastructureTotal from a dict
cluster_infrastructure_total_from_dict = ClusterInfrastructureTotal.from_dict(cluster_infrastructure_total_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


