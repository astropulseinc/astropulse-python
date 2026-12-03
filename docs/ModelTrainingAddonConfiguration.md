# ModelTrainingAddonConfiguration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**execution** | [**ModelTrainingAddonExecution**](ModelTrainingAddonExecution.md) | execution is how training runs retry their steps and stop their nodes. A run restarts after its code fails on a node up to 3 times, a fixed policy. Left out, every setting&#39;s default. | [optional] 
**identity** | [**AddonWorkloadIdentity**](AddonWorkloadIdentity.md) | identity is the cloud identity a run&#39;s bucket steps run as: the step that publishes its model, to write to &#x60;output&#x60;&#39;s bucket, and the step that reads a bucket input of the identity&#39;s cloud that Trainer&#39;s initializers cannot read. The training itself never runs as it. | [optional] 
**inputs** | [**ModelTrainingAddonInputs**](ModelTrainingAddonInputs.md) | inputs is how training runs read their base model and dataset. | [optional] 
**output** | [**ModelTrainingAddonOutput**](ModelTrainingAddonOutput.md) | output is where a run&#39;s model goes once the run succeeds. Left out, it stays on the run&#39;s workspace. | [optional] 
**workspace** | [**ModelTrainingAddonWorkspace**](ModelTrainingAddonWorkspace.md) | workspace is where training runs keep their files. Required before a training application can run on the cluster. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_configuration import ModelTrainingAddonConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonConfiguration from a JSON string
model_training_addon_configuration_instance = ModelTrainingAddonConfiguration.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonConfiguration.to_json())

# convert the object into a dict
model_training_addon_configuration_dict = model_training_addon_configuration_instance.to_dict()
# create an instance of ModelTrainingAddonConfiguration from a dict
model_training_addon_configuration_from_dict = ModelTrainingAddonConfiguration.from_dict(model_training_addon_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


