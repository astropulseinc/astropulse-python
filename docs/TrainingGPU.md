# TrainingGPU


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capacity_type** | [**WorkloadCapacityType**](WorkloadCapacityType.md) | capacityType is how the run&#39;s GPU nodes are bought. &#x60;Spot&#x60; needs &#x60;container.checkpointing: Resumable&#x60;, or a recipe whose &#x60;checkpointing&#x60; is &#x60;Resumable&#x60;; &#x60;Any&#x60; takes Spot only for such a run, and is &#x60;OnDemand&#x60; for any other. Omitted, &#x60;Any&#x60;. | [optional] 
**count_per_node** | **int** | countPerNode is how many GPUs each node of the run needs. | [optional] 
**model** | **str** | model is the GPU model as the machine catalog names it, such as &#x60;l4&#x60;, &#x60;a100&#x60; or &#x60;h100&#x60;. Omitted, any GPU of the vendor. | [optional] 
**vendor** | **str** | vendor is the GPU vendor, &#x60;nvidia&#x60; or &#x60;amd&#x60;. Omitted, &#x60;nvidia&#x60;. | [optional] [default to 'nvidia']

## Example

```python
from astropulse._generated.models.training_gpu import TrainingGPU

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingGPU from a JSON string
training_gpu_instance = TrainingGPU.from_json(json)
# print the JSON string representation of the object
print(TrainingGPU.to_json())

# convert the object into a dict
training_gpu_dict = training_gpu_instance.to_dict()
# create an instance of TrainingGPU from a dict
training_gpu_from_dict = TrainingGPU.from_dict(training_gpu_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


