# ModelFromRun


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application** | **str** | application is the application whose run saved the artifact. | [optional] 
**version** | **str** | version is the run, as the application&#39;s history names it: &#x60;v&#x60; and the run&#39;s number, with no leading zero, at most 10 characters, such as &#x60;v3&#x60;. Omitted, it is the newest run its history says can be served (&#x60;serveEligible&#x60;), a model or an adapter. | [optional] 

## Example

```python
from astropulse._generated.models.model_from_run import ModelFromRun

# TODO update the JSON string below
json = "{}"
# create an instance of ModelFromRun from a JSON string
model_from_run_instance = ModelFromRun.from_json(json)
# print the JSON string representation of the object
print(ModelFromRun.to_json())

# convert the object into a dict
model_from_run_dict = model_from_run_instance.to_dict()
# create an instance of ModelFromRun from a dict
model_from_run_from_dict = ModelFromRun.from_dict(model_from_run_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


