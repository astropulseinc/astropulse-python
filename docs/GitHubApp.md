# GitHubApp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The App&#39;s ID on GitHub; an installation of this App reports the same ID. | [optional] 
**slug** | **str** | The App&#39;s name in GitHub URLs, such as astropulse in https://github.com/apps/astropulse. | [optional] 
**url** | **str** | The App&#39;s page on GitHub. | [optional] 

## Example

```python
from astropulse._generated.models.git_hub_app import GitHubApp

# TODO update the JSON string below
json = "{}"
# create an instance of GitHubApp from a JSON string
git_hub_app_instance = GitHubApp.from_json(json)
# print the JSON string representation of the object
print(GitHubApp.to_json())

# convert the object into a dict
git_hub_app_dict = git_hub_app_instance.to_dict()
# create an instance of GitHubApp from a dict
git_hub_app_from_dict = GitHubApp.from_dict(git_hub_app_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


