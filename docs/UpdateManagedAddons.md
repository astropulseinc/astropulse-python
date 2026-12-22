# UpdateManagedAddons


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**all** | **bool** | all updates every installed add-on that has an update (&#x60;updatesTo&#x60; is set, or &#x60;status&#x60; is &#x60;UpdateAvailable&#x60;). | [optional] 
**names** | **List[str]** | names lists the add-ons to update, by name. Omitted or empty with &#x60;all&#x60; set updates every add-on that has an update. | [optional] 

## Example

```python
from astropulse._generated.models.update_managed_addons import UpdateManagedAddons

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateManagedAddons from a JSON string
update_managed_addons_instance = UpdateManagedAddons.from_json(json)
# print the JSON string representation of the object
print(UpdateManagedAddons.to_json())

# convert the object into a dict
update_managed_addons_dict = update_managed_addons_instance.to_dict()
# create an instance of UpdateManagedAddons from a dict
update_managed_addons_from_dict = UpdateManagedAddons.from_dict(update_managed_addons_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


