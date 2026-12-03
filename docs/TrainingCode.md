# TrainingCode


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** | path is the directory within the repository seen at &#x60;/workspace/code&#x60;, where the run&#39;s command runs, relative to its root, such as &#x60;train&#x60;. Omitted, the repository&#39;s root. | [optional] 
**repo_url** | **str** | repoURL is the repository&#39;s HTTPS URL, its host then owner and name, such as &#x60;https://github.com/acme/ranker&#x60;, with no credentials, query or fragment. | [optional] 
**target_revision** | **str** | targetRevision is the branch, tag or commit to check out. Omitted, the repository&#39;s default branch. | [optional] 

## Example

```python
from astropulse._generated.models.training_code import TrainingCode

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingCode from a JSON string
training_code_instance = TrainingCode.from_json(json)
# print the JSON string representation of the object
print(TrainingCode.to_json())

# convert the object into a dict
training_code_dict = training_code_instance.to_dict()
# create an instance of TrainingCode from a dict
training_code_from_dict = TrainingCode.from_dict(training_code_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


