# Repository


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repo** | [**Repo**](Repo.md) | repo is the Git repository and the chart&#39;s path within it. | [optional] 
**values** | [**Values**](Values.md) | values are the chart values. Omitted deploys the chart&#39;s own defaults. | [optional] 

## Example

```python
from astropulse._generated.models.repository import Repository

# TODO update the JSON string below
json = "{}"
# create an instance of Repository from a JSON string
repository_instance = Repository.from_json(json)
# print the JSON string representation of the object
print(Repository.to_json())

# convert the object into a dict
repository_dict = repository_instance.to_dict()
# create an instance of Repository from a dict
repository_from_dict = Repository.from_dict(repository_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


