# ClusterNodeRate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** | The ISO 4217 code &#x60;hourlyRate&#x60; and &#x60;monthlyRate&#x60; are in. | [optional] 
**hourly_rate** | **str** | One node for an hour: its vCPUs at &#x60;cpuCoreHour&#x60;, its memory in gigabytes of 2^30 bytes at &#x60;ramGbHour&#x60; and its GPUs at &#x60;gpuHour&#x60;, as Cost Visibility prices the same node, a decimal in &#x60;currency&#x60;; absent when the sheet cannot price it. | [optional] 
**machine_type** | **str** | The machine type. | [optional] 
**monthly_rate** | **str** | One node for a month, a decimal in &#x60;currency&#x60;, at 730 hours a month; absent when the sheet cannot price it. | [optional] 
**source** | [**ClusterPriceSource**](ClusterPriceSource.md) | Where &#x60;hourlyRate&#x60; comes from: always &#x60;PriceSheet&#x60;. | [optional] 
**unpriced** | [**ClusterInfrastructureUnpriced**](ClusterInfrastructureUnpriced.md) | Why the node has no &#x60;hourlyRate&#x60;: the sheet has no rate for its GPUs or other accelerators, or the machine carries a share of a GPU. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_node_rate import ClusterNodeRate

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterNodeRate from a JSON string
cluster_node_rate_instance = ClusterNodeRate.from_json(json)
# print the JSON string representation of the object
print(ClusterNodeRate.to_json())

# convert the object into a dict
cluster_node_rate_dict = cluster_node_rate_instance.to_dict()
# create an instance of ClusterNodeRate from a dict
cluster_node_rate_from_dict = ClusterNodeRate.from_dict(cluster_node_rate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


