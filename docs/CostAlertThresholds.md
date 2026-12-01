# CostAlertThresholds


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**absolute_floor_per_day** | **float** | absoluteFloorPerDay is the amount by which that day&#39;s cost must also exceed the daily average, in the currency of the cluster&#39;s cost. Omitted or 0 uses the platform&#39;s value. | [optional] 
**min_baseline_days** | **int** | minBaselineDays is the number of complete days of cost, up to 7, a cluster needs in the week before it is judged. Omitted or 0 uses the platform&#39;s value. | [optional] 
**percent_increase_threshold** | **float** | percentIncreaseThreshold is the percent by which a cluster&#39;s cost over the last day must exceed its daily average over the week before. Omitted or 0 uses the platform&#39;s value. | [optional] 

## Example

```python
from astropulse._generated.models.cost_alert_thresholds import CostAlertThresholds

# TODO update the JSON string below
json = "{}"
# create an instance of CostAlertThresholds from a JSON string
cost_alert_thresholds_instance = CostAlertThresholds.from_json(json)
# print the JSON string representation of the object
print(CostAlertThresholds.to_json())

# convert the object into a dict
cost_alert_thresholds_dict = cost_alert_thresholds_instance.to_dict()
# create an instance of CostAlertThresholds from a dict
cost_alert_thresholds_from_dict = CostAlertThresholds.from_dict(cost_alert_thresholds_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


