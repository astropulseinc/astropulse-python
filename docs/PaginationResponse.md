# PaginationResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**has_next** | **bool** | hasNext is true when a page follows this one. | [optional] 
**page** | **int** | page is this page&#39;s number, counting from 1. | [optional] 
**page_size** | **int** | pageSize is the most items a page holds. | [optional] 
**total_items** | **int** | totalItems is the number of items across all pages. | [optional] 
**total_pages** | **int** | totalPages is the number of pages. | [optional] 

## Example

```python
from astropulse._generated.models.pagination_response import PaginationResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PaginationResponse from a JSON string
pagination_response_instance = PaginationResponse.from_json(json)
# print the JSON string representation of the object
print(PaginationResponse.to_json())

# convert the object into a dict
pagination_response_dict = pagination_response_instance.to_dict()
# create an instance of PaginationResponse from a dict
pagination_response_from_dict = PaginationResponse.from_dict(pagination_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


