# ClusterAddonSupport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**deprecated_on** | **date** | The date this version was deprecated, as YYYY-MM-DD. | [optional] 
**end_of_support** | **date** | The date this version is retired, as YYYY-MM-DD. | [optional] 
**message** | **str** | Says what the version&#39;s support means and what to move to, as a whole sentence; empty for the recommended version and for a supported one with no end of support. | [optional] 
**recommended** | **str** | The version to move to. Empty when this is the recommended version, or when the add-on itself is deprecated. | [optional] 
**replaced_by** | **str** | The add-on to move to when the add-on itself is deprecated, such as gateway. | [optional] 
**status** | [**ClusterAddonSupportStatus**](ClusterAddonSupportStatus.md) | Where the version is in its support lifecycle. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_addon_support import ClusterAddonSupport

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterAddonSupport from a JSON string
cluster_addon_support_instance = ClusterAddonSupport.from_json(json)
# print the JSON string representation of the object
print(ClusterAddonSupport.to_json())

# convert the object into a dict
cluster_addon_support_dict = cluster_addon_support_instance.to_dict()
# create an instance of ClusterAddonSupport from a dict
cluster_addon_support_from_dict = ClusterAddonSupport.from_dict(cluster_addon_support_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


