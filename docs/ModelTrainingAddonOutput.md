# ModelTrainingAddonOutput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**bucket** | [**ModelTrainingAddonOutputBucket**](ModelTrainingAddonOutputBucket.md) | bucket is the bucket folder runs copy their models to. | [optional] 
**type** | [**ModelTrainingAddonOutputType**](ModelTrainingAddonOutputType.md) | type is where a run&#39;s model goes. Left out, it is &#x60;Bucket&#x60; when &#x60;bucket&#x60; is set. With neither set, on an EKS, GKE or AKS cluster AstroPulse created whose cloud connection created a bucket for models, a new install publishes to that bucket&#39;s &#x60;models&#x60; folder, shown in &#x60;bucket&#x60;; otherwise it is &#x60;Workspace&#x60;, which only a &#x60;Shared&#x60; workspace storage can serve. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_output import ModelTrainingAddonOutput

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonOutput from a JSON string
model_training_addon_output_instance = ModelTrainingAddonOutput.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonOutput.to_json())

# convert the object into a dict
model_training_addon_output_dict = model_training_addon_output_instance.to_dict()
# create an instance of ModelTrainingAddonOutput from a dict
model_training_addon_output_from_dict = ModelTrainingAddonOutput.from_dict(model_training_addon_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


