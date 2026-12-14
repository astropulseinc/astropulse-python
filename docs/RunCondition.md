# RunCondition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**last_transition_time** | **datetime** | lastTransitionTime is when the condition last changed; absent when it is not known. | [optional] 
**message** | **str** | message is what the cluster, or the platform for a run it ended, says about the condition; absent when it says nothing. | [optional] 
**reason** | [**RunConditionReason**](RunConditionReason.md) | reason is why the condition is as it is. | [optional] 
**status** | [**ConditionStatus**](ConditionStatus.md) | status is whether the condition holds. | [optional] 
**type** | [**RunConditionType**](RunConditionType.md) | type is which condition this is. | [optional] 

## Example

```python
from astropulse._generated.models.run_condition import RunCondition

# TODO update the JSON string below
json = "{}"
# create an instance of RunCondition from a JSON string
run_condition_instance = RunCondition.from_json(json)
# print the JSON string representation of the object
print(RunCondition.to_json())

# convert the object into a dict
run_condition_dict = run_condition_instance.to_dict()
# create an instance of RunCondition from a dict
run_condition_from_dict = RunCondition.from_dict(run_condition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


