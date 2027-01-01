# ClusterEstimateNodeGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | [**AcceleratorAttachment**](AcceleratorAttachment.md) | The GPU each node carries, as in the create request. Without &#x60;machineTypes&#x60;, the group is priced on the machine a create picks for it. | [optional] 
**availability_zones** | **List[str]** | The availability zones, as in the create request. The machine picked for a GPU is offered in each of them (default: the zones a new cluster gets). | [optional] 
**disk_size_gb** | **int** | System disk size per node in GiB (defaults to 100 GiB). | [optional] 
**instance_type** | **str** | How the nodes are bought, as the node group&#39;s &#x60;instanceType&#x60; in the create request. | [optional] 
**machine_types** | **List[str]** | The machine types, as in the create request. The group is priced on the first one, or on the cheapest for Spot. | [optional] 
**max_node** | **int** | Maximum number of nodes in the group. | [optional] 
**min_node** | **int** | Minimum number of nodes in the group. | [optional] 
**name** | **str** | The node group&#39;s name. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_estimate_node_group import ClusterEstimateNodeGroup

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterEstimateNodeGroup from a JSON string
cluster_estimate_node_group_instance = ClusterEstimateNodeGroup.from_json(json)
# print the JSON string representation of the object
print(ClusterEstimateNodeGroup.to_json())

# convert the object into a dict
cluster_estimate_node_group_dict = cluster_estimate_node_group_instance.to_dict()
# create an instance of ClusterEstimateNodeGroup from a dict
cluster_estimate_node_group_from_dict = ClusterEstimateNodeGroup.from_dict(cluster_estimate_node_group_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


