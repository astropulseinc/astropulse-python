# ModelAdapter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | name is the model name a request sends to reach the adapter: lowercase letters, digits and hyphens. | [optional] 
**uri** | **str** | uri is the adapter&#39;s folder as its trainer saved it, with its adapter config and weights: hf://&lt;org&gt;/&lt;repo&gt;, s3://, gs://, pvc://, or an Azure Blob URL. | [optional] 

## Example

```python
from astropulse._generated.models.model_adapter import ModelAdapter

# TODO update the JSON string below
json = "{}"
# create an instance of ModelAdapter from a JSON string
model_adapter_instance = ModelAdapter.from_json(json)
# print the JSON string representation of the object
print(ModelAdapter.to_json())

# convert the object into a dict
model_adapter_dict = model_adapter_instance.to_dict()
# create an instance of ModelAdapter from a dict
model_adapter_from_dict = ModelAdapter.from_dict(model_adapter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


