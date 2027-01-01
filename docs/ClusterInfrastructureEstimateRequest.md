# ClusterInfrastructureEstimateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**architecture** | [**CPUArchitecture**](CPUArchitecture.md) | The cluster&#39;s processor architecture, as &#x60;clusterSpec.architecture&#x60;. A node group that names a GPU is priced on a machine of this architecture (default &#x60;amd64&#x60;). | [optional] 
**autopilot** | **bool** | True for a GKE Autopilot cluster, whose pods are billed by use rather than by node. | [optional] 
**compute_mode** | [**EKSComputeMode**](EKSComputeMode.md) | An EKS cluster&#39;s compute mode, as &#x60;eks.computeMode&#x60; in the create request. | [optional] 
**control_plane** | [**ClusterEstimateControlPlane**](ClusterEstimateControlPlane.md) | Control plane nodes for a self-hosted cluster. | [optional] 
**existing_network** | **bool** | The cluster is created in a network you name, whose gateways are your own. | [optional] 
**kubernetes_version** | **str** | The Kubernetes version to estimate (for example, &#x60;1.31&#x60; on EKS to include extended support when applicable). | [optional] 
**node_groups** | [**List[ClusterEstimateNodeGroup]**](ClusterEstimateNodeGroup.md) | Node groups to include in the estimate, with the create request&#39;s names and defaults. | [optional] 
**price_sheet** | [**CostPriceSheet**](CostPriceSheet.md) | Optional custom rates, checked as the cost-visibility add-on checks them. When omitted, prices are at the cloud&#39;s published list price. | [optional] 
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


