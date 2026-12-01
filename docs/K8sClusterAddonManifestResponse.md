# K8sClusterAddonManifestResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**K8sClusterAddonManifest**](K8sClusterAddonManifest.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.k8s_cluster_addon_manifest_response import K8sClusterAddonManifestResponse

# TODO update the JSON string below
json = "{}"
# create an instance of K8sClusterAddonManifestResponse from a JSON string
k8s_cluster_addon_manifest_response_instance = K8sClusterAddonManifestResponse.from_json(json)
# print the JSON string representation of the object
print(K8sClusterAddonManifestResponse.to_json())

# convert the object into a dict
k8s_cluster_addon_manifest_response_dict = k8s_cluster_addon_manifest_response_instance.to_dict()
# create an instance of K8sClusterAddonManifestResponse from a dict
k8s_cluster_addon_manifest_response_from_dict = K8sClusterAddonManifestResponse.from_dict(k8s_cluster_addon_manifest_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


