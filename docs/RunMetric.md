# RunMetric


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | name is the metric&#39;s name, as the code gives it. | [optional] 
**value** | **str** | value is the metric&#39;s latest value, as the code wrote it. | [optional] 

## Example

```python
from astropulse._generated.models.run_metric import RunMetric

# TODO update the JSON string below
json = "{}"
# create an instance of RunMetric from a JSON string
run_metric_instance = RunMetric.from_json(json)
# print the JSON string representation of the object
print(RunMetric.to_json())

# convert the object into a dict
run_metric_dict = run_metric_instance.to_dict()
# create an instance of RunMetric from a dict
run_metric_from_dict = RunMetric.from_dict(run_metric_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


