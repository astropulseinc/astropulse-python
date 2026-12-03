# ApplicationResourceRequirements


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**limits** | [**ApplicationResourceList**](ApplicationResourceList.md) | The most CPU and memory each replica may use, at least &#x60;requests&#x60;. A value left out is the profile&#39;s maximum. | [optional] 
**requests** | [**ApplicationResourceList**](ApplicationResourceList.md) | The CPU and memory set aside for each replica. A value left out is its limit where one is set, and otherwise the profile&#39;s minimum. | [optional] 

## Example

```python
from astropulse._generated.models.application_resource_requirements import ApplicationResourceRequirements

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationResourceRequirements from a JSON string
application_resource_requirements_instance = ApplicationResourceRequirements.from_json(json)
# print the JSON string representation of the object
print(ApplicationResourceRequirements.to_json())

# convert the object into a dict
application_resource_requirements_dict = application_resource_requirements_instance.to_dict()
# create an instance of ApplicationResourceRequirements from a dict
application_resource_requirements_from_dict = ApplicationResourceRequirements.from_dict(application_resource_requirements_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


