# GKEGPULimit


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**max** | **int** | The most GPUs of this type its nodes carry across the cluster. | 
**type** | **str** | The GPU type as GKE names it, such as nvidia-l4 or nvidia-h100-80gb. | 

## Example

```python
from astropulse._generated.models.gkegpu_limit import GKEGPULimit

# TODO update the JSON string below
json = "{}"
# create an instance of GKEGPULimit from a JSON string
gkegpu_limit_instance = GKEGPULimit.from_json(json)
# print the JSON string representation of the object
print(GKEGPULimit.to_json())

# convert the object into a dict
gkegpu_limit_dict = gkegpu_limit_instance.to_dict()
# create an instance of GKEGPULimit from a dict
gkegpu_limit_from_dict = GKEGPULimit.from_dict(gkegpu_limit_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


