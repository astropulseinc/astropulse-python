# ModelServingRuntime


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adapters** | [**ModelServingAdapters**](ModelServingAdapters.md) | adapters says whether the runtime serves &#x60;source.model.adapters&#x60; beside the model: &#x60;Served&#x60;, or &#x60;NotServed&#x60; with &#x60;adaptersReason&#x60;. | [optional] 
**adapters_reason** | **str** | adaptersReason says which runtimes serve adapters, when this one does not; absent when it does. | [optional] 
**engines** | **List[str]** | engines are the short names &#x60;source.model.runtime.engine&#x60; also takes for the runtime, lowercase, such as &#x60;sklearn&#x60;; absent when it has none. | [optional] 
**formats** | [**List[ModelFormat]**](ModelFormat.md) | formats are the &#x60;source.model.format&#x60; values the runtime serves; the first is the one a model choosing this runtime sets. | [optional] 
**label** | **str** | label is the runtime&#39;s name for people, such as &#x60;scikit-learn&#x60;. | [optional] 
**name** | **str** | name is the runtime&#39;s name on the cluster, as &#x60;source.model.runtime.engine&#x60; takes it, such as &#x60;kserve-sklearnserver&#x60;. | [optional] 
**reads** | **str** | reads says which files the runtime loads from the folder &#x60;source.model.uri&#x60; names, and where they sit in it. | [optional] 
**serves** | **str** | serves says in a few words what kind of model the runtime serves, such as &#x60;Chat and text generation&#x60;. | [optional] 
**suggested_models** | [**List[SuggestedModel]**](SuggestedModel.md) | suggestedModels are models to start from on this runtime, in the order to offer them; absent when it suggests none. | [optional] 

## Example

```python
from astropulse._generated.models.model_serving_runtime import ModelServingRuntime

# TODO update the JSON string below
json = "{}"
# create an instance of ModelServingRuntime from a JSON string
model_serving_runtime_instance = ModelServingRuntime.from_json(json)
# print the JSON string representation of the object
print(ModelServingRuntime.to_json())

# convert the object into a dict
model_serving_runtime_dict = model_serving_runtime_instance.to_dict()
# create an instance of ModelServingRuntime from a dict
model_serving_runtime_from_dict = ModelServingRuntime.from_dict(model_serving_runtime_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


