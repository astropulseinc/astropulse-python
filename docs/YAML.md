# YAML


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exclude** | **str** | exclude is a glob of the files to leave out, such as &#x60;test-*.yaml&#x60;. Omitted leaves out none. | [optional] 
**include** | **str** | include is a glob of the files to deploy, such as &#x60;*.yaml&#x60;. Omitted deploys every manifest. | [optional] 
**recursive** | **bool** | recursive is true when the manifests in the directory&#39;s subdirectories are deployed too. Omitted is true. | [optional] [default to True]
**repo** | [**Repo**](Repo.md) | repo is the Git repository and the directory within it that holds the manifests. | [optional] 

## Example

```python
from astropulse._generated.models.yaml import YAML

# TODO update the JSON string below
json = "{}"
# create an instance of YAML from a JSON string
yaml_instance = YAML.from_json(json)
# print the JSON string representation of the object
print(YAML.to_json())

# convert the object into a dict
yaml_dict = yaml_instance.to_dict()
# create an instance of YAML from a dict
yaml_from_dict = YAML.from_dict(yaml_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


