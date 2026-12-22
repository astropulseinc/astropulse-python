# AddonFieldOption


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | The value for display, with what it is on this cluster. | [optional] 
**value** | **str** | The value as it is written in the configuration. | [optional] 

## Example

```python
from astropulse._generated.models.addon_field_option import AddonFieldOption

# TODO update the JSON string below
json = "{}"
# create an instance of AddonFieldOption from a JSON string
addon_field_option_instance = AddonFieldOption.from_json(json)
# print the JSON string representation of the object
print(AddonFieldOption.to_json())

# convert the object into a dict
addon_field_option_dict = addon_field_option_instance.to_dict()
# create an instance of AddonFieldOption from a dict
addon_field_option_from_dict = AddonFieldOption.from_dict(addon_field_option_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


