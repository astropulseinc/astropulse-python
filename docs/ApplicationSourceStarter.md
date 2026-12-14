# ApplicationSourceStarter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**description** | **str** | description says in one line what the starter runs. | [optional] 
**label** | **str** | label is the starter&#39;s name for people. | [optional] 
**name** | **str** | name identifies the starter, such as &#x60;oumi&#x60;. | [optional] 
**source** | [**ApplicationSource**](ApplicationSource.md) | source is the starter&#39;s source, in the shape &#x60;source&#x60; takes: apply it as it stands, or change it first. | [optional] 
**workspace_use** | **str** | workspaceUse says in one line where the starter&#39;s code reads its inputs and writes its checkpoints and output; absent for a source with no run workspace. | [optional] 

## Example

```python
from astropulse._generated.models.application_source_starter import ApplicationSourceStarter

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationSourceStarter from a JSON string
application_source_starter_instance = ApplicationSourceStarter.from_json(json)
# print the JSON string representation of the object
print(ApplicationSourceStarter.to_json())

# convert the object into a dict
application_source_starter_dict = application_source_starter_instance.to_dict()
# create an instance of ApplicationSourceStarter from a dict
application_source_starter_from_dict = ApplicationSourceStarter.from_dict(application_source_starter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


