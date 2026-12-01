# ApplicationCancelRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation_id** | **str** | An optional idempotency key. If omitted the server derives one from the version it cancels, so a repeat of the same cancel answers the same operation. | [optional] 
**reason** | **str** | An optional free-form audit reason. | [optional] 

## Example

```python
from astropulse._generated.models.application_cancel_request import ApplicationCancelRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationCancelRequest from a JSON string
application_cancel_request_instance = ApplicationCancelRequest.from_json(json)
# print the JSON string representation of the object
print(ApplicationCancelRequest.to_json())

# convert the object into a dict
application_cancel_request_dict = application_cancel_request_instance.to_dict()
# create an instance of ApplicationCancelRequest from a dict
application_cancel_request_from_dict = ApplicationCancelRequest.from_dict(application_cancel_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


