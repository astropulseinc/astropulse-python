# Image


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**port** | **int** | port is the container port the application listens on, from 1024 to 65535; a replica takes traffic, and reads ready, only once something answers there. Omitted is 8080. | [optional] [default to 8080]
**registry** | **str** | registry is the registry host the image is pulled from, such as &#x60;ghcr.io&#x60;. Omitted pulls from Docker Hub. | [optional] 
**repository** | **str** | repository is the image&#39;s name within its registry, such as &#x60;astropulse/latency&#x60;. | [optional] 
**tag** | **str** | tag is the image tag to deploy, such as &#x60;v1.0.0&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.image import Image

# TODO update the JSON string below
json = "{}"
# create an instance of Image from a JSON string
image_instance = Image.from_json(json)
# print the JSON string representation of the object
print(Image.to_json())

# convert the object into a dict
image_dict = image_instance.to_dict()
# create an instance of Image from a dict
image_from_dict = Image.from_dict(image_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


