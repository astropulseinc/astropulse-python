# ApplicationSourceVariable


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | description says what the variable holds. | [optional] 
**name** | **str** | name is the variable&#39;s name. | [optional] 
**secret** | **bool** | secret is true when the value is a credential, read from a Secret the platform places and never shown. | [optional] 
**set_when** | [**AddonFieldCondition**](AddonFieldCondition.md) | setWhen is the setting that decides whether the variable is set, such as &#x60;tracking.type&#x60; holding &#x60;WandB&#x60;; absent when every application of the source type gets it. | [optional] 

## Example

```python
from astropulse._generated.models.application_source_variable import ApplicationSourceVariable

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationSourceVariable from a JSON string
application_source_variable_instance = ApplicationSourceVariable.from_json(json)
# print the JSON string representation of the object
print(ApplicationSourceVariable.to_json())

# convert the object into a dict
application_source_variable_dict = application_source_variable_instance.to_dict()
# create an instance of ApplicationSourceVariable from a dict
application_source_variable_from_dict = ApplicationSourceVariable.from_dict(application_source_variable_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


