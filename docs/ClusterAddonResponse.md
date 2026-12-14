# ClusterAddonResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**ClusterAddon**](ClusterAddon.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_addon_response import ClusterAddonResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterAddonResponse from a JSON string
cluster_addon_response_instance = ClusterAddonResponse.from_json(json)
# print the JSON string representation of the object
print(ClusterAddonResponse.to_json())

# convert the object into a dict
cluster_addon_response_dict = cluster_addon_response_instance.to_dict()
# create an instance of ClusterAddonResponse from a dict
cluster_addon_response_from_dict = ClusterAddonResponse.from_dict(cluster_addon_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


