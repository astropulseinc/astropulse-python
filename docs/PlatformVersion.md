# PlatformVersion


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **str** | version is the platform&#39;s released version, the same one the API document names. | [optional] 

## Example

```python
from astropulse._generated.models.platform_version import PlatformVersion

# TODO update the JSON string below
json = "{}"
# create an instance of PlatformVersion from a JSON string
platform_version_instance = PlatformVersion.from_json(json)
# print the JSON string representation of the object
print(PlatformVersion.to_json())

# convert the object into a dict
platform_version_dict = platform_version_instance.to_dict()
# create an instance of PlatformVersion from a dict
platform_version_from_dict = PlatformVersion.from_dict(platform_version_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


