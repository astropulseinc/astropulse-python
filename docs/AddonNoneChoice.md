# AddonNoneChoice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | description says what the choice does. | [optional] 
**label** | **str** | label names the choice in the list, such as &#x60;None (CPU only)&#x60;. | [optional] 
**omits** | **str** | omits is the dotted path the choice leaves out: the setting itself, or a block that holds it, such as &#x60;resources&#x60;, with every setting in that block. Every block that contains the path is still sent, as &#x60;{}&#x60; when nothing else in it is set. A saved configuration shows, of the choices offered, the one with the shortest &#x60;omits&#x60; it lacks. | [optional] 
**visible_when** | [**AddonFieldCondition**](AddonFieldCondition.md) | visibleWhen is when the choice is offered; absent when it always is. | [optional] 

## Example

```python
from astropulse._generated.models.addon_none_choice import AddonNoneChoice

# TODO update the JSON string below
json = "{}"
# create an instance of AddonNoneChoice from a JSON string
addon_none_choice_instance = AddonNoneChoice.from_json(json)
# print the JSON string representation of the object
print(AddonNoneChoice.to_json())

# convert the object into a dict
addon_none_choice_dict = addon_none_choice_instance.to_dict()
# create an instance of AddonNoneChoice from a dict
addon_none_choice_from_dict = AddonNoneChoice.from_dict(addon_none_choice_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


