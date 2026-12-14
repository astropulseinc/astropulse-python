# FromRunResolution


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application** | **str** | The application whose run it is. | [optional] 
**artifact** | [**RunArtifact**](RunArtifact.md) | What the run saved; an adapter is served on the model under the application&#39;s name. | [optional] 
**model** | **str** | The model served: the run&#39;s own, or for a run that saved an adapter, the model it was trained from, which the adapter loads on. | [optional] 
**version** | **str** | The run, such as v3. | [optional] 

## Example

```python
from astropulse._generated.models.from_run_resolution import FromRunResolution

# TODO update the JSON string below
json = "{}"
# create an instance of FromRunResolution from a JSON string
from_run_resolution_instance = FromRunResolution.from_json(json)
# print the JSON string representation of the object
print(FromRunResolution.to_json())

# convert the object into a dict
from_run_resolution_dict = from_run_resolution_instance.to_dict()
# create an instance of FromRunResolution from a dict
from_run_resolution_from_dict = FromRunResolution.from_dict(from_run_resolution_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


