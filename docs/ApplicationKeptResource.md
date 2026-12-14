# ApplicationKeptResource


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **str** | kind is the resource&#39;s Kubernetes kind, such as Namespace. | [optional] 
**name** | **str** | name is the resource&#39;s name. | [optional] 
**reason** | **str** | reason is why the delete leaves it, and what to do if you no longer need it. | [optional] 

## Example

```python
from astropulse._generated.models.application_kept_resource import ApplicationKeptResource

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationKeptResource from a JSON string
application_kept_resource_instance = ApplicationKeptResource.from_json(json)
# print the JSON string representation of the object
print(ApplicationKeptResource.to_json())

# convert the object into a dict
application_kept_resource_dict = application_kept_resource_instance.to_dict()
# create an instance of ApplicationKeptResource from a dict
application_kept_resource_from_dict = ApplicationKeptResource.from_dict(application_kept_resource_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


