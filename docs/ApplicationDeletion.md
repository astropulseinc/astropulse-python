# ApplicationDeletion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**dry_run** | [**ApplicationDeleteDryRun**](ApplicationDeleteDryRun.md) | dryRun says what the delete would leave on the cluster. Nothing was deleted. | [optional] 

## Example

```python
from astropulse._generated.models.application_deletion import ApplicationDeletion

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationDeletion from a JSON string
application_deletion_instance = ApplicationDeletion.from_json(json)
# print the JSON string representation of the object
print(ApplicationDeletion.to_json())

# convert the object into a dict
application_deletion_dict = application_deletion_instance.to_dict()
# create an instance of ApplicationDeletion from a dict
application_deletion_from_dict = ApplicationDeletion.from_dict(application_deletion_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


