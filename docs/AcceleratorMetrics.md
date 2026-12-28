# AcceleratorMetrics


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**device_count** | **int** | deviceCount is how many devices the application held, a whole number to show: devices rounded up, so one held for part of the window counts as one. | [optional] 
**devices** | **float** | devices is the mean number of devices attributed to the application&#39;s pods. Fractional means its replica count changed mid-window, not that a device was shared. | [optional] 
**hardware_slowdown_fraction** | **float** | hardwareSlowdownFraction is the mean fraction (0..1) of the window the hardware slowed a device for an external power brake. | [optional] 
**memory_total_bytes** | **float** | memoryTotalBytes is the devices&#39; total memory, summed across them. | [optional] 
**memory_used_bytes** | **float** | memoryUsedBytes is the device memory the application held, summed across the devices. | [optional] 
**power_cap_fraction** | **float** | powerCapFraction is the mean fraction (0..1) of the window a device was slowed to stay under its power limit. | [optional] 
**power_watts** | **float** | powerWatts is the mean board power draw, summed across the devices. | [optional] 
**sm_occupancy** | **float** | smOccupancy is the mean fraction (0..1) of resident warp slots in use. Absent on devices that publish no profiling counters. | [optional] 
**source** | **str** | source is the exporter they were read from. | [optional] 
**temperature_celsius** | **float** | temperatureCelsius is the mean device temperature, averaged across them. | [optional] 
**thermal_fraction** | **float** | thermalFraction is the mean fraction (0..1) of the window a device was slowed because it ran too hot. | [optional] 
**throttle_cause** | **str** | throttleCause says in a few words what slowed the devices: \&quot;Power limit\&quot;, which is normal under sustained full load, \&quot;Too hot\&quot; or \&quot;Hardware slowdown\&quot;. Empty when nothing did or the cause is unknown. | [optional] 
**throttled_fraction** | **float** | throttledFraction is at least this fraction (0..1) of the window a device ran slower because of a power cap, a thermal limit or a hardware power brake: the largest of the three fractions below, since they can overlap. | [optional] 
**utilization** | **float** | utilization is the mean fraction (0..1) of the window the devices were executing any kernel; smOccupancy says how much of a device was in use. | [optional] 
**vendor** | [**AcceleratorVendor**](AcceleratorVendor.md) | vendor is the maker of the accelerators these numbers came from; absent when the catalog does not define it. | [optional] 
**xid_errors** | **float** | xidErrors is how many XID faults the devices reported during the window; above zero means a hardware or driver fault. | [optional] 

## Example

```python
from astropulse._generated.models.accelerator_metrics import AcceleratorMetrics

# TODO update the JSON string below
json = "{}"
# create an instance of AcceleratorMetrics from a JSON string
accelerator_metrics_instance = AcceleratorMetrics.from_json(json)
# print the JSON string representation of the object
print(AcceleratorMetrics.to_json())

# convert the object into a dict
accelerator_metrics_dict = accelerator_metrics_instance.to_dict()
# create an instance of AcceleratorMetrics from a dict
accelerator_metrics_from_dict = AcceleratorMetrics.from_dict(accelerator_metrics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


