# ModelTrainingAddonWorkspace


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**storage** | **str** | storage is the cluster storage binding workspaces are created from, by its name. A run on more than one node needs &#x60;Shared&#x60; storage. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_workspace import ModelTrainingAddonWorkspace

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonWorkspace from a JSON string
model_training_addon_workspace_instance = ModelTrainingAddonWorkspace.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonWorkspace.to_json())

# convert the object into a dict
model_training_addon_workspace_dict = model_training_addon_workspace_instance.to_dict()
# create an instance of ModelTrainingAddonWorkspace from a dict
model_training_addon_workspace_from_dict = ModelTrainingAddonWorkspace.from_dict(model_training_addon_workspace_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


