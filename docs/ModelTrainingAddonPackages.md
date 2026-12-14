# ModelTrainingAddonPackages


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**file_hosts** | **List[str]** | fileHosts are the hosts the package index serves package files from, when they are not the index&#39;s own host, such as &#x60;files.example.com&#x60;. Each is written like an &#x60;egress.hosts&#x60; entry and is set only together with &#x60;indexUrl&#x60;. | [optional] 
**index_url** | **str** | indexUrl is the Python package index a run&#39;s nodes install from, such as &#x60;https://pypi.example.com/simple&#x60;, an &#x60;https://&#x60; URL with no credentials in it. Left out, the add-on&#39;s default index. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_packages import ModelTrainingAddonPackages

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonPackages from a JSON string
model_training_addon_packages_instance = ModelTrainingAddonPackages.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonPackages.to_json())

# convert the object into a dict
model_training_addon_packages_dict = model_training_addon_packages_instance.to_dict()
# create an instance of ModelTrainingAddonPackages from a dict
model_training_addon_packages_from_dict = ModelTrainingAddonPackages.from_dict(model_training_addon_packages_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


