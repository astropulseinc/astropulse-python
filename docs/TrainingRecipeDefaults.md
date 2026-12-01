# TrainingRecipeDefaults


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**max_duration** | **str** | maxDuration is how long a run may run before it is stopped and fails, such as 24h. | [optional] 
**resources** | [**TrainingResources**](TrainingResources.md) | resources is the hardware a run gets when no size band applies; absent when the recipe sets none, so the run takes one node with no GPU. | [optional] 
**size_bands** | [**List[TrainingRecipeSizeBand]**](TrainingRecipeSizeBand.md) | sizeBands are the hardware a run gets by the size of its base model&#39;s files, smallest first; the run takes the first band its model fits. Absent when the recipe gives none. | [optional] 
**workspace** | [**TrainingWorkspace**](TrainingWorkspace.md) | workspace is the volume a run keeps its inputs, checkpoints and output on, when the run leaves &#x60;workspace&#x60; out. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe_defaults import TrainingRecipeDefaults

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipeDefaults from a JSON string
training_recipe_defaults_instance = TrainingRecipeDefaults.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipeDefaults.to_json())

# convert the object into a dict
training_recipe_defaults_dict = training_recipe_defaults_instance.to_dict()
# create an instance of TrainingRecipeDefaults from a dict
training_recipe_defaults_from_dict = TrainingRecipeDefaults.from_dict(training_recipe_defaults_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


