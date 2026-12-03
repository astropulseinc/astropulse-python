# TrainingRecipeDataset


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | description says in one line what the dataset holds, in the recipe&#39;s words. | [optional] 
**format** | [**TrainingRecipeDatasetFormat**](TrainingRecipeDatasetFormat.md) | format is the dataset&#39;s format, one of the recipe&#39;s &#x60;datasetFormats&#x60;. | [optional] 
**label** | **str** | label is the dataset&#39;s name for people. | [optional] 
**license** | **str** | license is the license the dataset is published under, as its publisher names it, such as &#x60;Apache-2.0&#x60;. | [optional] 
**uri** | **str** | uri is the dataset&#39;s address, as &#x60;source.training.dataset.uri&#x60; takes it, such as &#x60;hf://HuggingFaceTB/everyday-conversations-llama3.1-2k&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe_dataset import TrainingRecipeDataset

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipeDataset from a JSON string
training_recipe_dataset_instance = TrainingRecipeDataset.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipeDataset.to_json())

# convert the object into a dict
training_recipe_dataset_dict = training_recipe_dataset_instance.to_dict()
# create an instance of TrainingRecipeDataset from a dict
training_recipe_dataset_from_dict = TrainingRecipeDataset.from_dict(training_recipe_dataset_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


