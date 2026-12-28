# ApplicationDeleteDryRun


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_name** | **str** | applicationName is the application the delete was asked for. | [optional] 
**kept** | [**List[ApplicationKeptResource]**](ApplicationKeptResource.md) | kept is what the delete would leave on the cluster, each with why, such as a namespace you named or a custom resource definition the application&#39;s source includes; empty when nothing is listed. | [optional] 

## Example

```python
from astropulse._generated.models.application_delete_dry_run import ApplicationDeleteDryRun

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationDeleteDryRun from a JSON string
application_delete_dry_run_instance = ApplicationDeleteDryRun.from_json(json)
# print the JSON string representation of the object
print(ApplicationDeleteDryRun.to_json())

# convert the object into a dict
application_delete_dry_run_dict = application_delete_dry_run_instance.to_dict()
# create an instance of ApplicationDeleteDryRun from a dict
application_delete_dry_run_from_dict = ApplicationDeleteDryRun.from_dict(application_delete_dry_run_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


