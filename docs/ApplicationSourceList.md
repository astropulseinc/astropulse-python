# ApplicationSourceList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**next_page_token** | **str** | nextPageToken continues the listing as &#x60;pageToken&#x60;; absent on the last page. | [optional] 
**sources** | [**List[ApplicationSourceCatalogEntry]**](ApplicationSourceCatalogEntry.md) | sources are the page&#39;s source types. | [optional] 

## Example

```python
from astropulse._generated.models.application_source_list import ApplicationSourceList

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationSourceList from a JSON string
application_source_list_instance = ApplicationSourceList.from_json(json)
# print the JSON string representation of the object
print(ApplicationSourceList.to_json())

# convert the object into a dict
application_source_list_dict = application_source_list_instance.to_dict()
# create an instance of ApplicationSourceList from a dict
application_source_list_from_dict = ApplicationSourceList.from_dict(application_source_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


