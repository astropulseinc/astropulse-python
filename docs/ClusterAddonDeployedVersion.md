# ClusterAddonDeployedVersion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**addon_version** | **str** | The add-on version it deploys, as &#x60;spec.version&#x60; takes it; absent on a version recorded before it was kept. | [optional] 
**configuration** | [**ClusterAddonConfiguration**](ClusterAddonConfiguration.md) | The configuration it deploys; absent on a version recorded before it was kept. | [optional] 
**rollback_of** | **str** | The version it rolled back to, as vN; absent on a version that was applied. | [optional] 
**version** | **str** | The version as vN. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_addon_deployed_version import ClusterAddonDeployedVersion

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterAddonDeployedVersion from a JSON string
cluster_addon_deployed_version_instance = ClusterAddonDeployedVersion.from_json(json)
# print the JSON string representation of the object
print(ClusterAddonDeployedVersion.to_json())

# convert the object into a dict
cluster_addon_deployed_version_dict = cluster_addon_deployed_version_instance.to_dict()
# create an instance of ClusterAddonDeployedVersion from a dict
cluster_addon_deployed_version_from_dict = ClusterAddonDeployedVersion.from_dict(cluster_addon_deployed_version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


