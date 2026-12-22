# ClusterManagedAddon


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default_version** | **str** | defaultVersion is the provider&#39;s default version for the cluster&#39;s Kubernetes version. | [optional] 
**health** | **str** | health is the add-on&#39;s own status as the provider reports it, such as &#x60;ACTIVE&#x60; or &#x60;DEGRADED&#x60;. | [optional] 
**installed_version** | **str** | installedVersion is the version the cluster runs. | [optional] 
**latest_version** | **str** | latestVersion is the newest version the provider lists for the cluster&#39;s Kubernetes version. | [optional] 
**message** | **str** | message is what to do about the version, or why it could not be read. | [optional] 
**name** | **str** | name is the add-on&#39;s name as the cloud provider names it, such as &#x60;vpc-cni&#x60;. | [optional] 
**status** | [**ManagedAddonVersionStatus**](ManagedAddonVersionStatus.md) | status is how the installed version stands against the versions the provider lists. It is also &#x60;UpdateAvailable&#x60; when the version is current and an update changes a setting in the add-on&#39;s configuration, which &#x60;message&#x60; names. | [optional] 
**update_effect** | **str** | updateEffect is what an update does to the running cluster. | [optional] 
**updates_to** | **str** | updatesTo is the version an update moves the add-on to. Omitted when an update would not move it. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_managed_addon import ClusterManagedAddon

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterManagedAddon from a JSON string
cluster_managed_addon_instance = ClusterManagedAddon.from_json(json)
# print the JSON string representation of the object
print(ClusterManagedAddon.to_json())

# convert the object into a dict
cluster_managed_addon_dict = cluster_managed_addon_instance.to_dict()
# create an instance of ClusterManagedAddon from a dict
cluster_managed_addon_from_dict = ClusterManagedAddon.from_dict(cluster_managed_addon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


