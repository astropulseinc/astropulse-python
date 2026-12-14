# MetricsDimensions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**average_cpu_cores_used** | **float** | averageCpuCoresUsed is the CPU used across the reading. | [optional] 
**memory_working_set_bytes** | **float** | memoryWorkingSetBytes is the memory held across it. | [optional] 
**network_receive_bytes_per_second** | **float** | networkReceiveBytesPerSecond is the bytes received per second; absent, not zero, unless every sample in the reading measured network. | [optional] 
**network_transmit_bytes_per_second** | **float** | networkTransmitBytesPerSecond is the bytes sent per second; absent, not zero, unless every sample in the reading measured network. | [optional] 

## Example

```python
from astropulse._generated.models.metrics_dimensions import MetricsDimensions

# TODO update the JSON string below
json = "{}"
# create an instance of MetricsDimensions from a JSON string
metrics_dimensions_instance = MetricsDimensions.from_json(json)
# print the JSON string representation of the object
print(MetricsDimensions.to_json())

# convert the object into a dict
metrics_dimensions_dict = metrics_dimensions_instance.to_dict()
# create an instance of MetricsDimensions from a dict
metrics_dimensions_from_dict = MetricsDimensions.from_dict(metrics_dimensions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


