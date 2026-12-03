# TrainingInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**uri** | **str** | uri is where the model or data comes from, such as a Hugging Face repository (&#x60;hf://Qwen/Qwen3-0.6B&#x60;) or a folder in a bucket. It is written &#x60;hf://&lt;org&gt;/&lt;repo&gt;&#x60;, &#x60;s3://&lt;bucket&gt;/&lt;path&gt;&#x60;, &#x60;gs://&lt;bucket&gt;/&lt;path&gt;&#x60;, &#x60;https://&lt;account&gt;.blob.core.windows.net/&lt;container&gt;/&lt;path&gt;&#x60;, or an earlier run&#39;s artifact on this application&#39;s workspace, &#x60;pvc://&lt;claim&gt;/runs/v&lt;N&gt;/output&#x60;. It names no revision or object version and carries no credential. | [optional] 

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


