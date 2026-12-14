# TrainingRecipeList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**next_page_token** | **str** | nextPageToken continues the listing as &#x60;pageToken&#x60;; absent on the last page. | [optional] 
**notice** | [**Notice**](Notice.md) | notice says why &#x60;recipes&#x60; is empty and the one step that resolves it, such as installing the model-training add-on; absent when the cluster offers recipes. | [optional] 
**recipes** | [**List[TrainingRecipe]**](TrainingRecipe.md) | recipes are the page&#39;s recipes. | [optional] 
**reported_at** | **datetime** | reportedAt is when the cluster last reported the recipes it offers; absent when it has not reported them, so what it offers is not known and the list is empty. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe_list import TrainingRecipeList

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipeList from a JSON string
training_recipe_list_instance = TrainingRecipeList.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipeList.to_json())

# convert the object into a dict
training_recipe_list_dict = training_recipe_list_instance.to_dict()
# create an instance of TrainingRecipeList from a dict
training_recipe_list_from_dict = TrainingRecipeList.from_dict(training_recipe_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


