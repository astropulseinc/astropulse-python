# SuggestedModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**availability** | [**AcceleratorOfferAvailability**](AcceleratorOfferAvailability.md) | availability says whether the cluster can place a replica of the model: &#x60;Available&#x60;, &#x60;Unavailable&#x60; when it cannot place the GPU the model needs, or &#x60;Unknown&#x60; when its GPU capacity could not be checked. A model that needs a GPU is judged on a request for one GPU of any model, so the GPU&#39;s memory is not compared with the model&#39;s size; the dry run of the model does that. A model that serves on CPU is always &#x60;Available&#x60;. Absent on a training recipe&#39;s suggestion. | [optional] 
**availability_notice** | [**Notice**](Notice.md) | availabilityNotice says why the model is not &#x60;Available&#x60;, with the step that resolves it when there is one; absent when it is. | [optional] 
**description** | **str** | description says in one line what the model suits, such as &#x60;Small and fast, good to try first&#x60;. | [optional] 
**gpu_need** | [**ModelGPUNeed**](ModelGPUNeed.md) | gpuNeed says whether the model needs a GPU to serve: &#x60;Required&#x60;, or &#x60;Optional&#x60; when it also serves on CPU. Absent on a training recipe&#39;s suggestion. | [optional] 
**label** | **str** | label is the model&#39;s name for people. | [optional] 
**size_gib** | **float** | sizeGib is the total size of the model&#39;s files in GiB; on a training recipe, &#x60;defaults.sizeBands&#x60; says what hardware a run of a model that size gets. | [optional] 
**uri** | **str** | uri is the model&#39;s address, as &#x60;source.training.baseModel.uri&#x60; or &#x60;source.model.uri&#x60; takes it, such as &#x60;hf://Qwen/Qwen3-0.6B&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.suggested_model import SuggestedModel

# TODO update the JSON string below
json = "{}"
# create an instance of SuggestedModel from a JSON string
suggested_model_instance = SuggestedModel.from_json(json)
# print the JSON string representation of the object
print(SuggestedModel.to_json())

# convert the object into a dict
suggested_model_dict = suggested_model_instance.to_dict()
# create an instance of SuggestedModel from a dict
suggested_model_from_dict = SuggestedModel.from_dict(suggested_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


