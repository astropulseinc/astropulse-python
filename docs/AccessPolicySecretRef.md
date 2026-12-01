# AccessPolicySecretRef


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | name is the Secret&#39;s name, a DNS label. | [optional] 

## Example

```python
from astropulse._generated.models.access_policy_secret_ref import AccessPolicySecretRef

# TODO update the JSON string below
json = "{}"
# create an instance of AccessPolicySecretRef from a JSON string
access_policy_secret_ref_instance = AccessPolicySecretRef.from_json(json)
# print the JSON string representation of the object
print(AccessPolicySecretRef.to_json())

# convert the object into a dict
access_policy_secret_ref_dict = access_policy_secret_ref_instance.to_dict()
# create an instance of AccessPolicySecretRef from a dict
access_policy_secret_ref_from_dict = AccessPolicySecretRef.from_dict(access_policy_secret_ref_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


