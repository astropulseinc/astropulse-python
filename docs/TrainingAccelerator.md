# TrainingAccelerator


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**gpu** | [**TrainingGPU**](TrainingGPU.md) | gpu requests GPUs on each node. | [optional] 

## Example

```python
from astropulse._generated.models.training_accelerator import TrainingAccelerator

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingAccelerator from a JSON string
training_accelerator_instance = TrainingAccelerator.from_json(json)
# print the JSON string representation of the object
print(TrainingAccelerator.to_json())

# convert the object into a dict
training_accelerator_dict = training_accelerator_instance.to_dict()
# create an instance of TrainingAccelerator from a dict
training_accelerator_from_dict = TrainingAccelerator.from_dict(training_accelerator_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


