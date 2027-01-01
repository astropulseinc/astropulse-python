# ClusterInfrastructureExcluded


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | What is left out: a charge&#39;s &#x60;item&#x60;, a node group&#39;s name, or a short name for a cost that is in neither list, such as &#x60;State bucket&#x60;. | [optional] 
**reason** | [**ClusterInfrastructureUnpriced**](ClusterInfrastructureUnpriced.md) | Why it is not in the total. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_infrastructure_excluded import ClusterInfrastructureExcluded

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterInfrastructureExcluded from a JSON string
cluster_infrastructure_excluded_instance = ClusterInfrastructureExcluded.from_json(json)
# print the JSON string representation of the object
print(ClusterInfrastructureExcluded.to_json())

# convert the object into a dict
cluster_infrastructure_excluded_dict = cluster_infrastructure_excluded_instance.to_dict()
# create an instance of ClusterInfrastructureExcluded from a dict
cluster_infrastructure_excluded_from_dict = ClusterInfrastructureExcluded.from_dict(cluster_infrastructure_excluded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


