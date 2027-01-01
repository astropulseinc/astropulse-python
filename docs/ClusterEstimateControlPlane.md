# ClusterEstimateControlPlane


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**machine_types** | **List[str]** | Candidate machine types for control plane nodes. | [optional] 
**max_node** | **int** | Maximum control plane nodes per zone (defaults to 1). | [optional] 
**min_node** | **int** | Minimum control plane nodes per zone (defaults to 1). | [optional] 

## Example

```python
from astropulse._generated.models.cluster_estimate_control_plane import ClusterEstimateControlPlane

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterEstimateControlPlane from a JSON string
cluster_estimate_control_plane_instance = ClusterEstimateControlPlane.from_json(json)
# print the JSON string representation of the object
print(ClusterEstimateControlPlane.to_json())

# convert the object into a dict
cluster_estimate_control_plane_dict = cluster_estimate_control_plane_instance.to_dict()
# create an instance of ClusterEstimateControlPlane from a dict
cluster_estimate_control_plane_from_dict = ClusterEstimateControlPlane.from_dict(cluster_estimate_control_plane_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


