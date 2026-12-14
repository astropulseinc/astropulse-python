# ClusterManagedAddons


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**addons** | [**List[ClusterManagedAddon]**](ClusterManagedAddon.md) | addons lists each installed add-on. | [optional] 
**conflict_resolution** | [**ManagedAddonConflictResolution**](ManagedAddonConflictResolution.md) | conflictResolution is how an update treats a setting you changed on an add-on. | [optional] 
**kubernetes_version** | **str** | kubernetesVersion is the Kubernetes version the add-on versions are listed for. | [optional] 
**message** | **str** | message is why the add-ons do not apply or could not be read. Omitted when they were read. | [optional] 
**read_time** | **str** | readTime is when the add-ons were read from the cluster&#39;s cloud account. | [optional] 
**state** | [**ManagedAddonsState**](ManagedAddonsState.md) | state says whether the add-ons were read, do not apply to this cluster, or could not be read just now. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_managed_addons import ClusterManagedAddons

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterManagedAddons from a JSON string
cluster_managed_addons_instance = ClusterManagedAddons.from_json(json)
# print the JSON string representation of the object
print(ClusterManagedAddons.to_json())

# convert the object into a dict
cluster_managed_addons_dict = cluster_managed_addons_instance.to_dict()
# create an instance of ClusterManagedAddons from a dict
cluster_managed_addons_from_dict = ClusterManagedAddons.from_dict(cluster_managed_addons_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


