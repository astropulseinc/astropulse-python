# ApplicationResourceList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cpu** | **str** | An amount of CPU in cores, such as 250m (a quarter of a core) or 2. | [optional] 
**memory** | **str** | An amount of memory, such as 512Mi or 2Gi. | [optional] 

## Example

```python
from astropulse._generated.models.application_resource_list import ApplicationResourceList

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationResourceList from a JSON string
application_resource_list_instance = ApplicationResourceList.from_json(json)
# print the JSON string representation of the object
print(ApplicationResourceList.to_json())

# convert the object into a dict
application_resource_list_dict = application_resource_list_instance.to_dict()
# create an instance of ApplicationResourceList from a dict
application_resource_list_from_dict = ApplicationResourceList.from_dict(application_resource_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


