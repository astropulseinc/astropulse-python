# TrainingMLflow


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**experiment** | **str** | experiment is the name of the MLflow experiment the run is recorded in, created if it does not exist. | [optional] 

## Example

```python
from astropulse._generated.models.training_m_lflow import TrainingMLflow

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingMLflow from a JSON string
training_m_lflow_instance = TrainingMLflow.from_json(json)
# print the JSON string representation of the object
print(TrainingMLflow.to_json())

# convert the object into a dict
training_m_lflow_dict = training_m_lflow_instance.to_dict()
# create an instance of TrainingMLflow from a dict
training_m_lflow_from_dict = TrainingMLflow.from_dict(training_m_lflow_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


