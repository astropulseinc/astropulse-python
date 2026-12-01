# TrainingResumeFrom


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **str** | version is the earlier run, as the application&#39;s history names it: &#x60;v&#x60; and the run&#39;s number, with no leading zero, at most 10 characters, such as &#x60;v3&#x60;. Its folder must still be on the workspace, with its checkpoints in it. | [optional] 

## Example

```python
from astropulse._generated.models.training_resume_from import TrainingResumeFrom

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingResumeFrom from a JSON string
training_resume_from_instance = TrainingResumeFrom.from_json(json)
# print the JSON string representation of the object
print(TrainingResumeFrom.to_json())

# convert the object into a dict
training_resume_from_dict = training_resume_from_instance.to_dict()
# create an instance of TrainingResumeFrom from a dict
training_resume_from_from_dict = TrainingResumeFrom.from_dict(training_resume_from_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


