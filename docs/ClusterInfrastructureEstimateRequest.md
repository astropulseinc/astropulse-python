# ClusterInfrastructureEstimateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**compute_mode** | [**EKSComputeMode**](EKSComputeMode.md) | An EKS cluster&#39;s compute mode, as &#x60;eks.computeMode&#x60; in the create request. | [optional] 
**existing_network** | **bool** | The cluster is created in a network you name, whose gateways are your own. | [optional] 
**price_sheet** | [**CostPriceSheet**](CostPriceSheet.md) | Your rates, checked as the cost-visibility add-on checks them, so &#x60;cpuCoreHour&#x60; and &#x60;ramGbHour&#x60; are required. &#x60;cpuCoreHour&#x60;, &#x60;ramGbHour&#x60; and &#x60;gpuHour&#x60; price each machine type in &#x60;nodeRates&#x60;; &#x60;clusterManagementHour&#x60; prices the control plane; every other charge keeps its published price. | 
**private_cluster** | **bool** | A GKE cluster whose nodes have internal addresses only, as &#x60;gke.privateCluster&#x60;; other provisioners ignore it. | [optional] 
**provisioner** | [**ProvisionerType**](ProvisionerType.md) | The provisioner the cluster is created with. | 

## Example

```python
from astropulse._generated.models.cluster_infrastructure_estimate_request import ClusterInfrastructureEstimateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterInfrastructureEstimateRequest from a JSON string
cluster_infrastructure_estimate_request_instance = ClusterInfrastructureEstimateRequest.from_json(json)
# print the JSON string representation of the object
print(ClusterInfrastructureEstimateRequest.to_json())

# convert the object into a dict
cluster_infrastructure_estimate_request_dict = cluster_infrastructure_estimate_request_instance.to_dict()
# create an instance of ClusterInfrastructureEstimateRequest from a dict
cluster_infrastructure_estimate_request_from_dict = ClusterInfrastructureEstimateRequest.from_dict(cluster_infrastructure_estimate_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


