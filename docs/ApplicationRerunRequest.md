# ApplicationRerunRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation_id** | **str** | An optional idempotency key. If omitted the server derives one from the version whose spec runs again, so a repeat of the same rerun answers the same operation. | [optional] 
**reason** | **str** | An optional free-form audit reason. | [optional] 

## Example

```python
from astropulse._generated.models.application_rerun_request import ApplicationRerunRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationRerunRequest from a JSON string
application_rerun_request_instance = ApplicationRerunRequest.from_json(json)
# print the JSON string representation of the object
print(ApplicationRerunRequest.to_json())

# convert the object into a dict
application_rerun_request_dict = application_rerun_request_instance.to_dict()
# create an instance of ApplicationRerunRequest from a dict
application_rerun_request_from_dict = ApplicationRerunRequest.from_dict(application_rerun_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


