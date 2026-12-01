# ApplicationSourceListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**ApplicationSourceList**](ApplicationSourceList.md) | data is one page of the source types an application can be deployed from, with the settings each accepts. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.application_source_list_response import ApplicationSourceListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationSourceListResponse from a JSON string
application_source_list_response_instance = ApplicationSourceListResponse.from_json(json)
# print the JSON string representation of the object
print(ApplicationSourceListResponse.to_json())

# convert the object into a dict
application_source_list_response_dict = application_source_list_response_instance.to_dict()
# create an instance of ApplicationSourceListResponse from a dict
application_source_list_response_from_dict = ApplicationSourceListResponse.from_dict(application_source_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


