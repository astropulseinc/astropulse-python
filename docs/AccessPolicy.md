# AccessPolicy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**api_version** | **str** | apiVersion is always platform.astropulse.io/v1. | [optional] 
**kind** | **str** | kind is always AccessPolicy. | [optional] 
**metadata** | [**ObjectMeta**](ObjectMeta.md) | metadata is the policy&#39;s name, a DNS label of at most 63 characters, and its annotations. | [optional] 
**open_endpoints** | **List[str]** | openEndpoints names the applications whose open endpoint this policy currently protects. Set by AstroPulse; ignored on apply. | [optional] 
**references** | **List[str]** | references names the applications deployed with this policy that still exist; the policy cannot be deleted while any is listed. Set by AstroPulse; ignored on apply. | [optional] 
**revision** | **int** | revision is the policy&#39;s revision number. On update, send the current one; zero creates a new policy. | [optional] 
**spec** | [**AccessPolicySpec**](AccessPolicySpec.md) | spec is how callers authenticate: exactly one of jwt or apiKeys. | [optional] 
**updated_at** | **str** | updatedAt is when this revision was saved. Set by AstroPulse; ignored on apply. | [optional] 

## Example

```python
from astropulse._generated.models.access_policy import AccessPolicy

# TODO update the JSON string below
json = "{}"
# create an instance of AccessPolicy from a JSON string
access_policy_instance = AccessPolicy.from_json(json)
# print the JSON string representation of the object
print(AccessPolicy.to_json())

# convert the object into a dict
access_policy_dict = access_policy_instance.to_dict()
# create an instance of AccessPolicy from a dict
access_policy_from_dict = AccessPolicy.from_dict(access_policy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


