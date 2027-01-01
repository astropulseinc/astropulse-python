# ClusterInfrastructureEstimate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**charges** | [**List[ClusterInfrastructureCharge]**](ClusterInfrastructureCharge.md) | The charges outside the cluster&#39;s nodes, which are priced on their machine types. | [optional] 
**node_groups** | [**List[ClusterNodeGroupEstimate]**](ClusterNodeGroupEstimate.md) | Each node group&#39;s estimated cost at its minimum and maximum counts. | [optional] 
**node_rates** | [**List[ClusterNodeRate]**](ClusterNodeRate.md) | Each machine type in the region, one node of it priced at your price sheet; only in an estimate at your rates. | [optional] 
**provider** | [**Provider**](Provider.md) | The cloud. | [optional] 
**provisioner** | [**ProvisionerType**](ProvisionerType.md) | The provisioner the cluster is created with. | [optional] 
**region** | **str** | The cloud region. | [optional] 
**total** | [**ClusterInfrastructureTotal**](ClusterInfrastructureTotal.md) | The summed hourly and monthly estimate for the cluster, with everything left out. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_infrastructure_estimate import ClusterInfrastructureEstimate

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterInfrastructureEstimate from a JSON string
cluster_infrastructure_estimate_instance = ClusterInfrastructureEstimate.from_json(json)
# print the JSON string representation of the object
print(ClusterInfrastructureEstimate.to_json())

# convert the object into a dict
cluster_infrastructure_estimate_dict = cluster_infrastructure_estimate_instance.to_dict()
# create an instance of ClusterInfrastructureEstimate from a dict
cluster_infrastructure_estimate_from_dict = ClusterInfrastructureEstimate.from_dict(cluster_infrastructure_estimate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


