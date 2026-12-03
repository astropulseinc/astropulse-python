# MetricsSeriesPoint


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | [**AcceleratorMetrics**](AcceleratorMetrics.md) | accelerator is what the accelerators the application&#39;s pods hold did over the window, present only for an application actually holding a device while the accelerator-metrics add-on is installed. | [optional] 
**average_cpu_cores_used** | **float** | averageCpuCoresUsed is the CPU the application used across the window. | [optional] 
**complete** | **bool** | complete is false when the window is missing a measurement for some of the application&#39;s instances. | [optional] 
**inference** | [**InferenceMetrics**](InferenceMetrics.md) | inference is what the serving runtime measured, present only for an application that serves a model. | [optional] 
**memory_working_set_bytes** | **float** | memoryWorkingSetBytes is the memory it held. | [optional] 
**network_receive_bytes_per_second** | **float** | networkReceiveBytesPerSecond is the bytes received per second; present only when source is kubelet-summary, absent rather than zero otherwise. | [optional] 
**network_transmit_bytes_per_second** | **float** | networkTransmitBytesPerSecond is the bytes sent per second; present only when source is kubelet-summary, absent rather than zero otherwise. | [optional] 
**queue** | [**QueueMetrics**](QueueMetrics.md) | queue is what the cluster&#39;s workload queue did with the application&#39;s replicas, present only for an application whose pods name a queue while the workload-queueing add-on is installed. | [optional] 
**source** | **str** | source is where the point was read from: kubelet-summary, metrics-api or prometheus. Only kubelet-summary measures network. | [optional] 
**window_end** | **str** | windowEnd is when it closed. | [optional] 
**window_start** | **str** | windowStart is when this sample&#39;s window opened. | [optional] 

## Example

```python
from astropulse._generated.models.metrics_series_point import MetricsSeriesPoint

# TODO update the JSON string below
json = "{}"
# create an instance of MetricsSeriesPoint from a JSON string
metrics_series_point_instance = MetricsSeriesPoint.from_json(json)
# print the JSON string representation of the object
print(MetricsSeriesPoint.to_json())

# convert the object into a dict
metrics_series_point_dict = metrics_series_point_instance.to_dict()
# create an instance of MetricsSeriesPoint from a dict
metrics_series_point_from_dict = MetricsSeriesPoint.from_dict(metrics_series_point_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


