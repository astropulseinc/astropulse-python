# TrainingRunRecipe


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | name is the recipe to run, as the cluster&#39;s training recipes list names it, such as &#x60;astro-sft&#x60;. | [optional] 
**settings** | **Dict[str, str]** | settings are the recipe&#39;s settings the run sets, by their lowerCamelCase &#x60;field&#x60; such as &#x60;epochs&#x60;, each value written as text and checked against the setting&#39;s type, enum and bounds. Omitted, the recipe&#39;s own. | [optional] 

## Example

```python
from astropulse._generated.models.training_run_recipe import TrainingRunRecipe

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRunRecipe from a JSON string
training_run_recipe_instance = TrainingRunRecipe.from_json(json)
# print the JSON string representation of the object
print(TrainingRunRecipe.to_json())

# convert the object into a dict
training_run_recipe_dict = training_run_recipe_instance.to_dict()
# create an instance of TrainingRunRecipe from a dict
training_run_recipe_from_dict = TrainingRunRecipe.from_dict(training_run_recipe_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


