# TrainingRecipeListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**TrainingRecipeList**](TrainingRecipeList.md) | data is one page of the training recipes the cluster offers. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe_list_response import TrainingRecipeListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipeListResponse from a JSON string
training_recipe_list_response_instance = TrainingRecipeListResponse.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipeListResponse.to_json())

# convert the object into a dict
training_recipe_list_response_dict = training_recipe_list_response_instance.to_dict()
# create an instance of TrainingRecipeListResponse from a dict
training_recipe_list_response_from_dict = TrainingRecipeListResponse.from_dict(training_recipe_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


