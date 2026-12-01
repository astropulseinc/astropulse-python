# Repo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** | path is the directory within the repository. | [optional] 
**release_name** | **str** | releaseName is the Helm release name for a &#x60;Repository&#x60; source. Omitted is the application&#39;s name. It cannot change once set. | [optional] 
**repo_url** | **str** | repoURL is the Git repository, as an &#x60;https://&#x60; URL ending in &#x60;.git&#x60; or a &#x60;git@&#x60; address. | [optional] 
**target_revision** | **str** | targetRevision is the branch, tag or commit to deploy. | [optional] 

## Example

```python
from astropulse._generated.models.repo import Repo

# TODO update the JSON string below
json = "{}"
# create an instance of Repo from a JSON string
repo_instance = Repo.from_json(json)
# print the JSON string representation of the object
print(Repo.to_json())

# convert the object into a dict
repo_dict = repo_instance.to_dict()
# create an instance of Repo from a dict
repo_from_dict = Repo.from_dict(repo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


