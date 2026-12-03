# TrainingRecipeBaseModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | description says in one line what the model suits, in the recipe&#39;s words, such as &#x60;Small and fast, good to try first&#x60;. | [optional] 
**label** | **str** | label is the model&#39;s name for people. | [optional] 
**size_gib** | **float** | sizeGib is the total size of the model&#39;s files in GiB, as the recipe gives it; &#x60;defaults.sizeBands&#x60; says what hardware a run of a model that size gets. | [optional] 
**uri** | **str** | uri is the model&#39;s address, as &#x60;source.training.baseModel.uri&#x60; takes it, such as &#x60;hf://Qwen/Qwen3-0.6B&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe_base_model import TrainingRecipeBaseModel

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipeBaseModel from a JSON string
training_recipe_base_model_instance = TrainingRecipeBaseModel.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipeBaseModel.to_json())

# convert the object into a dict
training_recipe_base_model_dict = training_recipe_base_model_instance.to_dict()
# create an instance of TrainingRecipeBaseModel from a dict
training_recipe_base_model_from_dict = TrainingRecipeBaseModel.from_dict(training_recipe_base_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


