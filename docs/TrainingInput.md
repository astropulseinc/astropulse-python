# TrainingInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**uri** | **str** | uri is where the model or data comes from: a Hugging Face repository, &#x60;hf://&lt;org&gt;/&lt;repo&gt;&#x60; or &#x60;hf://&lt;org&gt;/&lt;repo&gt;:&lt;revision&gt;&#x60; for a branch, tag or commit (&#x60;hf://Qwen/Qwen3-0.6B&#x60;), a folder in a bucket, &#x60;s3://&lt;bucket&gt;/&lt;path&gt;&#x60;, &#x60;gs://&lt;bucket&gt;/&lt;path&gt;&#x60; or &#x60;https://&lt;account&gt;.blob.core.windows.net/&lt;container&gt;/&lt;path&gt;&#x60;, or an earlier run&#39;s artifact on this application&#39;s workspace, &#x60;pvc://&lt;claim&gt;/runs/v&lt;N&gt;/output&#x60;. A repository is read at the commit its revision, or &#x60;main&#x60; when it names none, had when the spec was applied; a bucket is read as it is when the run starts, so the URI names no object version, and it carries no credential. | [optional] 

## Example

```python
from astropulse._generated.models.training_input import TrainingInput

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingInput from a JSON string
training_input_instance = TrainingInput.from_json(json)
# print the JSON string representation of the object
print(TrainingInput.to_json())

# convert the object into a dict
training_input_dict = training_input_instance.to_dict()
# create an instance of TrainingInput from a dict
training_input_from_dict = TrainingInput.from_dict(training_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


