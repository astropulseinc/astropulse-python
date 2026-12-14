# ModelTrainingAddonOutputBucket


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**region** | **str** | region is the AWS region an &#x60;s3://&#x60; bucket is in, such as &#x60;us-east-1&#x60;; required for &#x60;s3://&#x60; and not used for other buckets. | [optional] 
**uri** | **str** | uri is the folder, such as &#x60;s3://acme-ml-models/runs&#x60;, &#x60;gs://acme-ml-models/runs&#x60; or &#x60;https://acme.blob.core.windows.net/models/runs&#x60;, its path using only letters, digits and &#x60;- _ . &#x3D;&#x60;; each run&#39;s model is copied to a new folder of its own under it, named after the application and the run and never used again. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_output_bucket import ModelTrainingAddonOutputBucket

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonOutputBucket from a JSON string
model_training_addon_output_bucket_instance = ModelTrainingAddonOutputBucket.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonOutputBucket.to_json())

# convert the object into a dict
model_training_addon_output_bucket_dict = model_training_addon_output_bucket_instance.to_dict()
# create an instance of ModelTrainingAddonOutputBucket from a dict
model_training_addon_output_bucket_from_dict = ModelTrainingAddonOutputBucket.from_dict(model_training_addon_output_bucket_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


