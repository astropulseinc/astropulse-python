# TrainingWandB


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entity** | **str** | entity is the W&amp;B team or user that owns the project. Omitted, the integration&#39;s default entity, else the API key&#39;s own user. | [optional] 
**project** | **str** | project is the W&amp;B project the run is logged to, created if it does not exist. | [optional] 

## Example

```python
from astropulse._generated.models.training_wand_b import TrainingWandB

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingWandB from a JSON string
training_wand_b_instance = TrainingWandB.from_json(json)
# print the JSON string representation of the object
print(TrainingWandB.to_json())

# convert the object into a dict
training_wand_b_dict = training_wand_b_instance.to_dict()
# create an instance of TrainingWandB from a dict
training_wand_b_from_dict = TrainingWandB.from_dict(training_wand_b_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


