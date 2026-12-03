# UserProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **str** | createdAt is the timestamp when the user account was created (RFC 3339 format). | [optional] 
**current_org_id** | **str** | currentOrgId is the user&#39;s currently active organization ID. | [optional] 
**email** | **str** | email is the user&#39;s email address. | [optional] 
**identity_provider** | **str** | identityProvider is the sign-in method the user registered with. | [optional] 
**login_count** | **int** | loginCount is the total number of times the user has logged in. | [optional] 
**name** | **str** | name is the user&#39;s display name. | [optional] 
**organization** | [**List[Organization]**](Organization.md) | organization contains all organizations the user belongs to. | [optional] 
**preferred_organization_id** | **str** | preferredOrganizationId is the user&#39;s default organization ID. | [optional] 
**roles** | **List[str]** | roles is the list of roles assigned to the user. | [optional] 
**user_id** | **str** | userId is the unique user identifier (UUID format). | [optional] 

## Example

```python
from astropulse._generated.models.user_profile import UserProfile

# TODO update the JSON string below
json = "{}"
# create an instance of UserProfile from a JSON string
user_profile_instance = UserProfile.from_json(json)
# print the JSON string representation of the object
print(UserProfile.to_json())

# convert the object into a dict
user_profile_dict = user_profile_instance.to_dict()
# create an instance of UserProfile from a dict
user_profile_from_dict = UserProfile.from_dict(user_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


