# TrainingRecipe


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**architectures** | [**List[CPUArchitecture]**](CPUArchitecture.md) | architectures are the node architectures the recipe&#39;s image runs on; a run is refused on a cluster with none of them. Absent when the recipe declares none, so it is not checked. | [optional] 
**base_model_weight_formats** | [**List[TrainingRecipeWeightFormat]**](TrainingRecipeWeightFormat.md) | baseModelWeightFormats are the weight file formats a run of the recipe downloads and loads its base model from; a Hugging Face model without weights in one of them is refused. | [optional] 
**checkpointing** | [**TrainingCheckpointing**](TrainingCheckpointing.md) | checkpointing is what the recipe&#39;s runs do when they stop and start again. A &#x60;Resumable&#x60; recipe&#39;s runs resume from their latest checkpoint, so they may take &#x60;Spot&#x60; capacity and &#x60;resumeFrom&#x60;. | [optional] 
**dataset_formats** | [**List[TrainingRecipeDatasetFormat]**](TrainingRecipeDatasetFormat.md) | datasetFormats are the dataset formats the recipe reads. | [optional] 
**defaults** | [**TrainingRecipeDefaults**](TrainingRecipeDefaults.md) | defaults is what a run gets for the &#x60;resources&#x60;, &#x60;maxDuration&#x60; and &#x60;workspace&#x60; it leaves out. | [optional] 
**description** | **str** | description is what the recipe does, in its own words. | [optional] 
**label** | **str** | label is the recipe&#39;s name for people. | [optional] 
**method** | [**TrainingRecipeMethod**](TrainingRecipeMethod.md) | method is the training method the recipe runs. | [optional] 
**name** | **str** | name is what &#x60;source.training.recipe.name&#x60; names, such as &#x60;sft&#x60;. | [optional] 
**recommended** | **bool** | recommended is true for the recipe the cluster&#39;s platform team recommends. At most one recipe on a cluster is recommended; when several claim it, none is. | [optional] 
**sample_dataset** | [**TrainingRecipeDataset**](TrainingRecipeDataset.md) | sampleDataset is a dataset in a format the recipe reads, to try a first run with; absent when the recipe offers none. | [optional] 
**settings** | [**List[AddonConfigurationField]**](AddonConfigurationField.md) | settings are what &#x60;source.training.recipe.settings&#x60; may set, each keyed by its &#x60;path&#x60;, in the shape the add-on and source catalog describe a setting; absent when the recipe takes none. | [optional] 
**suggested_base_models** | [**List[TrainingRecipeBaseModel]**](TrainingRecipeBaseModel.md) | suggestedBaseModels are base models the recipe suggests a run start from, in the recipe&#39;s order; absent when it suggests none. | [optional] 
**summary** | **str** | summary says in one sentence of at most 80 characters what the recipe is for, in its own words; absent when the recipe gives none. | [optional] 
**weights** | [**TrainingRecipeWeights**](TrainingRecipeWeights.md) | weights is what the recipe trains: every weight of the model, or an adapter it merges into them; the run&#39;s artifact is a full model either way. | [optional] 

## Example

```python
from astropulse._generated.models.training_recipe import TrainingRecipe

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRecipe from a JSON string
training_recipe_instance = TrainingRecipe.from_json(json)
# print the JSON string representation of the object
print(TrainingRecipe.to_json())

# convert the object into a dict
training_recipe_dict = training_recipe_instance.to_dict()
# create an instance of TrainingRecipe from a dict
training_recipe_from_dict = TrainingRecipe.from_dict(training_recipe_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


