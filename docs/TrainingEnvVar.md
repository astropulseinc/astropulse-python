# TrainingEnvVar


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | name is the variable&#39;s name: letters, digits and underscores, not starting with a digit or with &#x60;ASTRO_&#x60;. | [optional] 
**value** | **str** | value is the variable&#39;s value. Omitted, the variable is set and empty. | [optional] 

## Example

```python
from astropulse._generated.models.training_env_var import TrainingEnvVar

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingEnvVar from a JSON string
training_env_var_instance = TrainingEnvVar.from_json(json)
# print the JSON string representation of the object
print(TrainingEnvVar.to_json())

# convert the object into a dict
training_env_var_dict = training_env_var_instance.to_dict()
# create an instance of TrainingEnvVar from a dict
training_env_var_from_dict = TrainingEnvVar.from_dict(training_env_var_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


