# AddonResources


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cpu** | **str** | An amount of CPU in cores, such as 250m (a quarter of a core) or 2. | [optional] 
**memory** | **str** | An amount of memory, such as 512Mi or 2Gi. | [optional] 

## Example

```python
from astropulse._generated.models.addon_resources import AddonResources

# TODO update the JSON string below
json = "{}"
# create an instance of AddonResources from a JSON string
addon_resources_instance = AddonResources.from_json(json)
# print the JSON string representation of the object
print(AddonResources.to_json())

# convert the object into a dict
addon_resources_dict = addon_resources_instance.to_dict()
# create an instance of AddonResources from a dict
addon_resources_from_dict = AddonResources.from_dict(addon_resources_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


