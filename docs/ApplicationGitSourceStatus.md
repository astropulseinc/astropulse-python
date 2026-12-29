# ApplicationGitSourceStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**configured_ref** | **str** | The branch, tag or commit the source names, as it was applied. | [optional] 
**git_commit_sha** | **str** | The commit AstroPulse last deployed from the repository; absent until one was deployed, or when it could not be read. | [optional] 
**not_applied_commit** | **str** | The branch&#39;s newer commit AstroPulse deployed on its own and that does not run yet: its last try did not go through, and AstroPulse tries it again by itself. Absent while paused, or when a later deploy replaced the try. | [optional] 
**paused** | **bool** | Whether AstroPulse holds the application&#39;s automated sync because its organization may not read the repository now: new commits are not deployed until it may again, and the application keeps running what it last deployed. | [optional] 
**paused_at** | **datetime** | When the automated sync was paused; present only while paused, and when it is known. | [optional] 
**paused_reason** | **str** | Why the automated sync is paused, in AstroPulse&#39;s words; present only while paused. | [optional] 

## Example

```python
from astropulse._generated.models.application_git_source_status import ApplicationGitSourceStatus

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationGitSourceStatus from a JSON string
application_git_source_status_instance = ApplicationGitSourceStatus.from_json(json)
# print the JSON string representation of the object
print(ApplicationGitSourceStatus.to_json())

# convert the object into a dict
application_git_source_status_dict = application_git_source_status_instance.to_dict()
# create an instance of ApplicationGitSourceStatus from a dict
application_git_source_status_from_dict = ApplicationGitSourceStatus.from_dict(application_git_source_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


