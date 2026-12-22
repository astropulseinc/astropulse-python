# UpgradePlanManagedAddon


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conflict_resolution** | [**ManagedAddonConflictResolution**](ManagedAddonConflictResolution.md) | conflictResolution is how the update treats a setting you changed on the add-on. | [optional] 
**effect** | **str** | effect is what the update does to the running cluster. | [optional] 
**from_version** | **str** | fromVersion is the version it runs now. | [optional] 
**name** | **str** | name is the add-on&#39;s name. | [optional] 
**to_version** | **str** | toVersion is the version it moves to; the same as &#x60;fromVersion&#x60; when the update changes only its configuration. | [optional] 

## Example

```python
from astropulse._generated.models.upgrade_plan_managed_addon import UpgradePlanManagedAddon

# TODO update the JSON string below
json = "{}"
# create an instance of UpgradePlanManagedAddon from a JSON string
upgrade_plan_managed_addon_instance = UpgradePlanManagedAddon.from_json(json)
# print the JSON string representation of the object
print(UpgradePlanManagedAddon.to_json())

# convert the object into a dict
upgrade_plan_managed_addon_dict = upgrade_plan_managed_addon_instance.to_dict()
# create an instance of UpgradePlanManagedAddon from a dict
upgrade_plan_managed_addon_from_dict = UpgradePlanManagedAddon.from_dict(upgrade_plan_managed_addon_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


