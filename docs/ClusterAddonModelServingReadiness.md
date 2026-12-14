# ClusterAddonModelServingReadiness


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**runtimes** | [**List[ModelServingRuntime]**](ModelServingRuntime.md) | runtimes are the serving runtimes a model on this cluster is served with, chosen by &#x60;source.model.format&#x60;, in the order a format&#39;s default runtime is chosen. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_addon_model_serving_readiness import ClusterAddonModelServingReadiness

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterAddonModelServingReadiness from a JSON string
cluster_addon_model_serving_readiness_instance = ClusterAddonModelServingReadiness.from_json(json)
# print the JSON string representation of the object
print(ClusterAddonModelServingReadiness.to_json())

# convert the object into a dict
cluster_addon_model_serving_readiness_dict = cluster_addon_model_serving_readiness_instance.to_dict()
# create an instance of ClusterAddonModelServingReadiness from a dict
cluster_addon_model_serving_readiness_from_dict = ClusterAddonModelServingReadiness.from_dict(cluster_addon_model_serving_readiness_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


