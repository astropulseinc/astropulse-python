# TrainingRecipeError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | message says why the recipe is not offered. | [optional] 
**name** | **str** | name is the recipe&#39;s name; absent for the recipes left out of the cluster&#39;s report. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe_error import TrainingRecipeError

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipeError from a JSON string
training_recipe_error_instance = TrainingRecipeError.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipeError.to_json())

# convert the object into a dict
training_recipe_error_dict = training_recipe_error_instance.to_dict()
# create an instance of TrainingRecipeError from a dict
training_recipe_error_from_dict = TrainingRecipeError.from_dict(training_recipe_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


