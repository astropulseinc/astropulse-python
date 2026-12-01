# PlatformVersionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**PlatformVersion**](PlatformVersion.md) | data is the version of the AstroPulse platform that answers. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.platform_version_response import PlatformVersionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PlatformVersionResponse from a JSON string
platform_version_response_instance = PlatformVersionResponse.from_json(json)
# print the JSON string representation of the object
print(PlatformVersionResponse.to_json())

# convert the object into a dict
platform_version_response_dict = platform_version_response_instance.to_dict()
# create an instance of PlatformVersionResponse from a dict
platform_version_response_from_dict = PlatformVersionResponse.from_dict(platform_version_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


