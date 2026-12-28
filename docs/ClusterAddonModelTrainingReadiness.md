# ClusterAddonModelTrainingReadiness


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**notices** | [**List[Notice]**](Notice.md) | notices say why training cannot run yet, each with the one step that resolves it; absent when &#x60;ready&#x60; is true or not known. | [optional] 
**ready** | **bool** | ready is whether training applications can run on the cluster now: the add-on&#39;s health checks pass and its configuration names what a run needs. Absent when it is not known: the add-on is still being installed, or its health is not reported. | [optional] 
**recipe_count** | **int** | recipeCount is how many training recipes the cluster offers that run on its nodes; absent when the cluster has not reported them, so the number is not known. | [optional] 
**recipe_errors** | [**List[TrainingRecipeError]**](TrainingRecipeError.md) | recipeErrors are the cluster&#39;s recipes that are not offered or whose image runs on none of its nodes&#39; architectures, each with why; absent when there are none. | [optional] 
**recipes_notice** | [**Notice**](Notice.md) | recipesNotice says why &#x60;recipeCount&#x60; is absent: the recipes could not be read just now, the cluster has not reported them yet, or its agent is too old to report them; absent when the count is known. | [optional] 
**runtimes** | **List[str]** | runtimes are the training runtimes a &#x60;Container&#x60; run on this cluster can name in &#x60;source.training.container.runtime&#x60;: &#x60;astro-pytorch&#x60;, each other built-in runtime the add-on has installed, such as &#x60;astro-jax&#x60;, and each of the cluster&#39;s own that a run can use; absent when the cluster has not reported them. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_addon_model_training_readiness import ClusterAddonModelTrainingReadiness

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterAddonModelTrainingReadiness from a JSON string
cluster_addon_model_training_readiness_instance = ClusterAddonModelTrainingReadiness.from_json(json)
# print the JSON string representation of the object
print(ClusterAddonModelTrainingReadiness.to_json())

# convert the object into a dict
cluster_addon_model_training_readiness_dict = cluster_addon_model_training_readiness_instance.to_dict()
# create an instance of ClusterAddonModelTrainingReadiness from a dict
cluster_addon_model_training_readiness_from_dict = ClusterAddonModelTrainingReadiness.from_dict(cluster_addon_model_training_readiness_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


