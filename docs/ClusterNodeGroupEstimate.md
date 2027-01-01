# ClusterNodeGroupEstimate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** | The ISO 4217 code for the rate and amounts. | [optional] 
**disk_size_gb** | **int** | Each node&#39;s system disk in GiB. | [optional] 
**group** | [**ClusterCostGroup**](ClusterCostGroup.md) | The part of the cluster&#39;s cost the group is in: &#x60;ControlPlane&#x60; for a self-hosted control plane&#39;s machines, otherwise &#x60;Nodes&#x60;. | [optional] 
**hourly_max** | **str** | The group per hour at &#x60;maxNode&#x60; nodes, in &#x60;currency&#x60;. | [optional] 
**hourly_min** | **str** | The group per hour at &#x60;minNode&#x60; nodes, in &#x60;currency&#x60;. | [optional] 
**hourly_rate** | **str** | One node for an hour, a decimal in &#x60;currency&#x60;; absent when the group has no price. | [optional] 
**instance_type** | **str** | How the nodes are bought, as the node group&#39;s &#x60;instanceType&#x60; in the request. | [optional] 
**machine_type** | **str** | The machine type the group is priced on. | [optional] 
**max_node** | **int** | How many nodes the maximum amounts are for, across all zones. | [optional] 
**min_node** | **int** | How many nodes the minimum amounts are for, across all zones. | [optional] 
**monthly_max** | **str** | The group per month at &#x60;maxNode&#x60; nodes, in &#x60;currency&#x60;, at 730 hours a month. | [optional] 
**monthly_min** | **str** | The group per month at &#x60;minNode&#x60; nodes, in &#x60;currency&#x60;, at 730 hours a month. | [optional] 
**name** | **str** | The node group&#39;s name. | [optional] 
**note** | **str** | What to know about the price, such as a Reserved group priced at the On-Demand rate. | [optional] 
**source** | [**ClusterPriceSource**](ClusterPriceSource.md) | Where &#x60;hourlyRate&#x60; was read. | [optional] 
**unpriced** | [**ClusterInfrastructureUnpriced**](ClusterInfrastructureUnpriced.md) | Why the group has no &#x60;hourlyRate&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_node_group_estimate import ClusterNodeGroupEstimate

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterNodeGroupEstimate from a JSON string
cluster_node_group_estimate_instance = ClusterNodeGroupEstimate.from_json(json)
# print the JSON string representation of the object
print(ClusterNodeGroupEstimate.to_json())

# convert the object into a dict
cluster_node_group_estimate_dict = cluster_node_group_estimate_instance.to_dict()
# create an instance of ClusterNodeGroupEstimate from a dict
cluster_node_group_estimate_from_dict = ClusterNodeGroupEstimate.from_dict(cluster_node_group_estimate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


