# ModelTrainingAddonInputs


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**region** | **str** | region is the AWS region the &#x60;s3://&#x60; buckets runs read a base model or dataset from are in, such as &#x60;eu-west-1&#x60;; required for a run with an &#x60;s3://&#x60; input, and not used for other inputs. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_inputs import ModelTrainingAddonInputs

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonInputs from a JSON string
model_training_addon_inputs_instance = ModelTrainingAddonInputs.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonInputs.to_json())

# convert the object into a dict
model_training_addon_inputs_dict = model_training_addon_inputs_instance.to_dict()
# create an instance of ModelTrainingAddonInputs from a dict
model_training_addon_inputs_from_dict = ModelTrainingAddonInputs.from_dict(model_training_addon_inputs_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


