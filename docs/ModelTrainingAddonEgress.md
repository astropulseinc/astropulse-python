# ModelTrainingAddonEgress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cidrs** | **List[str]** | cidrs are the address ranges a run reaches directly on every TCP and UDP port but 3129, such as &#x60;10.0.0.0/16&#x60;. Together they cannot hold every IPv4 or every IPv6 address. | [optional] 
**hosts** | **List[str]** | hosts are the host names a run reaches on any port, such as &#x60;huggingface.co&#x60;, or &#x60;*.hf.co&#x60; for every name under &#x60;hf.co&#x60;. A run whose inputs, code repository or tracker reach a host not listed here or in &#x60;cidrs&#x60;, where AstroPulse can tell, is refused on the field that names it. The package index&#39;s hosts and &#x60;output&#x60;&#39;s bucket are reached without being listed. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_egress import ModelTrainingAddonEgress

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonEgress from a JSON string
model_training_addon_egress_instance = ModelTrainingAddonEgress.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonEgress.to_json())

# convert the object into a dict
model_training_addon_egress_dict = model_training_addon_egress_instance.to_dict()
# create an instance of ModelTrainingAddonEgress from a dict
model_training_addon_egress_from_dict = ModelTrainingAddonEgress.from_dict(model_training_addon_egress_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


