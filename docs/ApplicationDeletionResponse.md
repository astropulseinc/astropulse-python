# ApplicationDeletionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**ApplicationDeletion**](ApplicationDeletion.md) | data is the deletion preview: what the delete would leave on the cluster. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.application_deletion_response import ApplicationDeletionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationDeletionResponse from a JSON string
application_deletion_response_instance = ApplicationDeletionResponse.from_json(json)
# print the JSON string representation of the object
print(ApplicationDeletionResponse.to_json())

# convert the object into a dict
application_deletion_response_dict = application_deletion_response_instance.to_dict()
# create an instance of ApplicationDeletionResponse from a dict
application_deletion_response_from_dict = ApplicationDeletionResponse.from_dict(application_deletion_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


