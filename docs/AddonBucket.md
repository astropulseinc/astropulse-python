# AddonBucket


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**uri** | **str** | uri is the folder, at most 128 characters, its path using only letters, digits and &#x60;- _ . &#x3D;&#x60;, such as &#x60;s3://acme-ml-models/base&#x60;, &#x60;gs://acme-ml-models/base&#x60; or &#x60;https://acme.blob.core.windows.net/models/base&#x60;; everything under it may be read. | [optional] 

## Example

```python
from astropulse._generated.models.addon_bucket import AddonBucket

# TODO update the JSON string below
json = "{}"
# create an instance of AddonBucket from a JSON string
addon_bucket_instance = AddonBucket.from_json(json)
# print the JSON string representation of the object
print(AddonBucket.to_json())

# convert the object into a dict
addon_bucket_dict = addon_bucket_instance.to_dict()
# create an instance of AddonBucket from a dict
addon_bucket_from_dict = AddonBucket.from_dict(addon_bucket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


