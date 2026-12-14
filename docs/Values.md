# Values


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**files** | **List[str]** | files are the values files, used when &#x60;type&#x60; is &#x60;Files&#x60;; for a &#x60;Repository&#x60; source they are relative to &#x60;path&#x60;. | [optional] 
**object** | **object** | object is the values written inline, used when &#x60;type&#x60; is &#x60;Object&#x60;. They are kept in the version history as written, so pass a secret by reference to a Kubernetes Secret the chart reads. | [optional] 
**type** | [**HelmValueType**](HelmValueType.md) | type is where the values are written: &#x60;Files&#x60; or &#x60;Object&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.values import Values

# TODO update the JSON string below
json = "{}"
# create an instance of Values from a JSON string
values_instance = Values.from_json(json)
# print the JSON string representation of the object
print(Values.to_json())

# convert the object into a dict
values_dict = values_instance.to_dict()
# create an instance of Values from a dict
values_from_dict = Values.from_dict(values_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


