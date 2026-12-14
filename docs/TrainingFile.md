# TrainingFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**content** | **str** | content is the file&#39;s text, its lines kept as written. | [optional] 
**path** | **str** | path is where the file is mounted, relative to &#x60;/config&#x60;, such as &#x60;train.yaml&#x60; or &#x60;configs/train.yaml&#x60;: letters, digits, dots, hyphens and underscores between slashes. | [optional] 

## Example

```python
from astropulse._generated.models.training_file import TrainingFile

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingFile from a JSON string
training_file_instance = TrainingFile.from_json(json)
# print the JSON string representation of the object
print(TrainingFile.to_json())

# convert the object into a dict
training_file_dict = training_file_instance.to_dict()
# create an instance of TrainingFile from a dict
training_file_from_dict = TrainingFile.from_dict(training_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


