# Helm


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**repo** | [**HelmRepo**](HelmRepo.md) | repo is the chart repository and the chart to deploy from it. | [optional] 
**values** | [**Values**](Values.md) | values are the chart values. Omitted deploys the chart&#39;s own defaults. | [optional] 

## Example

```python
from astropulse._generated.models.helm import Helm

# TODO update the JSON string below
json = "{}"
# create an instance of Helm from a JSON string
helm_instance = Helm.from_json(json)
# print the JSON string representation of the object
print(Helm.to_json())

# convert the object into a dict
helm_dict = helm_instance.to_dict()
# create an instance of Helm from a dict
helm_from_dict = Helm.from_dict(helm_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


