# AddonFieldOptions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | The setting&#39;s dotted path, as in configuration. | [optional] 
**values** | [**List[AddonFieldOption]**](AddonFieldOption.md) | The values, in the order to offer them. | [optional] 

## Example

```python
from astropulse._generated.models.addon_field_options import AddonFieldOptions

# TODO update the JSON string below
json = "{}"
# create an instance of AddonFieldOptions from a JSON string
addon_field_options_instance = AddonFieldOptions.from_json(json)
# print the JSON string representation of the object
print(AddonFieldOptions.to_json())

# convert the object into a dict
addon_field_options_dict = addon_field_options_instance.to_dict()
# create an instance of AddonFieldOptions from a dict
addon_field_options_from_dict = AddonFieldOptions.from_dict(addon_field_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


