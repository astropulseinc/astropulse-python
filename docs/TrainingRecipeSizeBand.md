# TrainingRecipeSizeBand


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | label says the band in one plain line, such as &#x60;Default for models up to 0.5 GiB: no GPU, 24 GiB memory&#x60;. | [optional] 
**max_model_size_gib** | **float** | maxModelSizeGib is the largest total size of the base model&#39;s files, in GiB, the band is for. | [optional] 
**resources** | [**TrainingResources**](TrainingResources.md) | resources is the default hardware of a run of a model in the band. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe_size_band import TrainingRecipeSizeBand

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipeSizeBand from a JSON string
training_recipe_size_band_instance = TrainingRecipeSizeBand.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipeSizeBand.to_json())

# convert the object into a dict
training_recipe_size_band_dict = training_recipe_size_band_instance.to_dict()
# create an instance of TrainingRecipeSizeBand from a dict
training_recipe_size_band_from_dict = TrainingRecipeSizeBand.from_dict(training_recipe_size_band_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


