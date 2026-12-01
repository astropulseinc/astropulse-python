# TrainingTracking


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mlflow** | [**TrainingMLflow**](TrainingMLflow.md) | mlflow is where the run reports in MLflow, set when &#x60;type&#x60; is &#x60;MLflow&#x60;. | [optional] 
**type** | [**TrainingTrackerType**](TrainingTrackerType.md) | type is the tracker, one the organization has connected as an integration: &#x60;WandB&#x60; (Weights &amp; Biases) or &#x60;MLflow&#x60;. | [optional] 
**wandb** | [**TrainingWandB**](TrainingWandB.md) | wandb is where the run reports in Weights &amp; Biases, set when &#x60;type&#x60; is &#x60;WandB&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.training_tracking import TrainingTracking

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingTracking from a JSON string
training_tracking_instance = TrainingTracking.from_json(json)
# print the JSON string representation of the object
print(TrainingTracking.to_json())

# convert the object into a dict
training_tracking_dict = training_tracking_instance.to_dict()
# create an instance of TrainingTracking from a dict
training_tracking_from_dict = TrainingTracking.from_dict(training_tracking_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


