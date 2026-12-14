# ApplicationSourceCatalogEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**configuration** | [**List[AddonConfigurationField]**](AddonConfigurationField.md) | configuration is what this source type accepts under &#x60;configurationProperty&#x60;, flattened to dotted paths. | [optional] 
**configuration_property** | **str** | configurationProperty is the property under &#x60;source&#x60; this source type&#39;s settings are written under, such as &#x60;model&#x60;. | [optional] 
**environment** | [**List[ApplicationSourceVariable]**](ApplicationSourceVariable.md) | environment are the variables the platform sets for the code this source type runs, beside the ones the application sets; absent when it sets none. | [optional] 
**shared_configuration** | [**List[AddonConfigurationField]**](AddonConfigurationField.md) | sharedConfiguration lists the application settings written beside &#x60;source&#x60; that this source type takes: &#x60;namespace&#x60; and &#x60;syncType&#x60; for every source type, &#x60;externalAccess&#x60; for one that serves traffic and &#x60;resources&#x60; for an image, flattened to dotted paths, with the values this source type refuses marked unavailable. | [optional] 
**starters** | [**List[ApplicationSourceStarter]**](ApplicationSourceStarter.md) | starters are working sources of this type to start an application from, by name; absent when there are none. | [optional] 
**type** | [**SourceType**](SourceType.md) | type is the source type, as &#x60;source.type&#x60; takes it. | [optional] 

## Example

```python
from astropulse._generated.models.application_source_catalog_entry import ApplicationSourceCatalogEntry

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationSourceCatalogEntry from a JSON string
application_source_catalog_entry_instance = ApplicationSourceCatalogEntry.from_json(json)
# print the JSON string representation of the object
print(ApplicationSourceCatalogEntry.to_json())

# convert the object into a dict
application_source_catalog_entry_dict = application_source_catalog_entry_instance.to_dict()
# create an instance of ApplicationSourceCatalogEntry from a dict
application_source_catalog_entry_from_dict = ApplicationSourceCatalogEntry.from_dict(application_source_catalog_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


