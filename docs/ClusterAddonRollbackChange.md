# ClusterAddonRollbackChange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | [**ClusterAddonDeployedVersion**](ClusterAddonDeployedVersion.md) | The version the add-on runs now, with what it deploys. | [optional] 
**to** | [**ClusterAddonDeployedVersion**](ClusterAddonDeployedVersion.md) | The version the rollback returns the add-on to, with what it deploys. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_addon_rollback_change import ClusterAddonRollbackChange

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterAddonRollbackChange from a JSON string
cluster_addon_rollback_change_instance = ClusterAddonRollbackChange.from_json(json)
# print the JSON string representation of the object
print(ClusterAddonRollbackChange.to_json())

# convert the object into a dict
cluster_addon_rollback_change_dict = cluster_addon_rollback_change_instance.to_dict()
# create an instance of ClusterAddonRollbackChange from a dict
cluster_addon_rollback_change_from_dict = ClusterAddonRollbackChange.from_dict(cluster_addon_rollback_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


