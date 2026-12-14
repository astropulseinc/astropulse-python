# K8sVersionSupportWindow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**extended_support_charged** | **bool** | True when the provider charges more while a cluster runs this version in extended support. | [optional] 
**extended_support_ends_at** | **date** | The date extended support of this version ends; absent when the provider offers none. | [optional] 
**kubernetes_version** | **str** | The Kubernetes minor version, for example \&quot;1.33\&quot;. | [optional] 
**standard_support_ends_at** | **date** | The date standard support of this version ends. | [optional] 

## Example

```python
from astropulse._generated.models.k8s_version_support_window import K8sVersionSupportWindow

# TODO update the JSON string below
json = "{}"
# create an instance of K8sVersionSupportWindow from a JSON string
k8s_version_support_window_instance = K8sVersionSupportWindow.from_json(json)
# print the JSON string representation of the object
print(K8sVersionSupportWindow.to_json())

# convert the object into a dict
k8s_version_support_window_dict = k8s_version_support_window_instance.to_dict()
# create an instance of K8sVersionSupportWindow from a dict
k8s_version_support_window_from_dict = K8sVersionSupportWindow.from_dict(k8s_version_support_window_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


