# GitHubAppResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**GitHubApp**](GitHubApp.md) | data is the GitHub App AstroPulse connects repositories through. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.git_hub_app_response import GitHubAppResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GitHubAppResponse from a JSON string
git_hub_app_response_instance = GitHubAppResponse.from_json(json)
# print the JSON string representation of the object
print(GitHubAppResponse.to_json())

# convert the object into a dict
git_hub_app_response_dict = git_hub_app_response_instance.to_dict()
# create an instance of GitHubAppResponse from a dict
git_hub_app_response_from_dict = GitHubAppResponse.from_dict(git_hub_app_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


