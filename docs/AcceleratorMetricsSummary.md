# AcceleratorMetricsSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device_count** | **int** | deviceCount is the most devices the application held in any window of the range, a whole number to show. | [optional] 
**devices** | **float** | devices is the mean number of devices the application held over the range. | [optional] 
**hardware_slowdown_fraction** | **float** | hardwareSlowdownFraction is the mean fraction (0..1) of the range the hardware slowed a device for an external power brake. | [optional] 
**measured_seconds** | **float** | measuredSeconds is how much of the requested range had stored windows behind it. | [optional] 
**memory_total_bytes** | **float** | memoryTotalBytes is the devices&#39; total memory, summed across them. | [optional] 
**memory_used_bytes** | **float** | memoryUsedBytes is the mean device memory held, summed across the devices. | [optional] 
**power_cap_fraction** | **float** | powerCapFraction is the mean fraction (0..1) of the range a device was slowed to stay under its power limit. | [optional] 
**power_watts** | **float** | powerWatts is the mean board power draw, summed across the devices. | [optional] 
**sm_occupancy** | **float** | smOccupancy is the mean fraction (0..1) of resident warp slots in use over the range. | [optional] 
**source** | **str** | source is the exporter they were read from, as on AcceleratorMetrics. | [optional] 
**temperature_celsius** | **float** | temperatureCelsius is the mean device temperature, averaged across them. | [optional] 
**thermal_fraction** | **float** | thermalFraction is the mean fraction (0..1) of the range a device was slowed because it ran too hot. | [optional] 
**throttle_cause** | **str** | throttleCause says in a few words what slowed the devices: \&quot;Power limit\&quot;, which is normal under sustained full load, \&quot;Too hot\&quot; or \&quot;Hardware slowdown\&quot;. Empty when nothing did or the cause is unknown. | [optional] 
**throttled_fraction** | **float** | throttledFraction is at least this fraction (0..1) of the range a device ran slower for a power cap, a thermal limit or a hardware power brake. | [optional] 
**utilization** | **float** | utilization is the mean fraction (0..1) of the range the devices were executing any kernel. | [optional] 
**vendor** | [**AcceleratorVendor**](AcceleratorVendor.md) | vendor is the maker of the accelerators these numbers came from; absent when the catalog does not define it. | [optional] 
**xid_errors** | **float** | xidErrors is how many XID faults the devices reported across the range, in total. | [optional] 

## Example

```python
from astropulse._generated.models.accelerator_metrics_summary import AcceleratorMetricsSummary

# TODO update the JSON string below
json = "{}"
# create an instance of AcceleratorMetricsSummary from a JSON string
accelerator_metrics_summary_instance = AcceleratorMetricsSummary.from_json(json)
# print the JSON string representation of the object
print(AcceleratorMetricsSummary.to_json())

# convert the object into a dict
accelerator_metrics_summary_dict = accelerator_metrics_summary_instance.to_dict()
# create an instance of AcceleratorMetricsSummary from a dict
accelerator_metrics_summary_from_dict = AcceleratorMetricsSummary.from_dict(accelerator_metrics_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


