# HelmRepo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chart_name** | **str** | chartName is the chart&#39;s name in the repository. It cannot change once set. | [optional] 
**chart_version** | **str** | chartVersion is the chart version to deploy. | [optional] 
**release_name** | **str** | releaseName is the Helm release name. Omitted is the application&#39;s name. It cannot change once set. | [optional] 
**repo_url** | **str** | repoURL is the chart repository: an &#x60;https://&#x60;, &#x60;oci://&#x60; or Git address, or an in-cluster &#x60;http://&#x60; service address. | [optional] 

## Example

```python
from astropulse._generated.models.helm_repo import HelmRepo

# TODO update the JSON string below
json = "{}"
# create an instance of HelmRepo from a JSON string
helm_repo_instance = HelmRepo.from_json(json)
# print the JSON string representation of the object
print(HelmRepo.to_json())

# convert the object into a dict
helm_repo_dict = helm_repo_instance.to_dict()
# create an instance of HelmRepo from a dict
helm_repo_from_dict = HelmRepo.from_dict(helm_repo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


