# TrainingRunCost


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**capacity_type** | [**WorkloadCapacityType**](WorkloadCapacityType.md) | capacityType is the purchase option the prices are for: OnDemand, or Spot for a pool that buys only Spot. | [optional] 
**instance_type** | **str** | instanceType is the instance each node is priced as, the cheapest priced one the GPU node pool launches for a node, such as g6.xlarge. | [optional] 
**message** | **str** | message says the estimate, or why there is none, in a sentence. | [optional] 
**price_for_max_duration** | **str** | priceForMaxDuration is every node&#39;s price for an hour times maxDuration, the time limit on the run&#39;s code, in USD; downloads, setup and publishing run outside that limit and are not counted. | [optional] 
**price_per_hour** | **str** | pricePerHour is every node&#39;s price for an hour, in USD, such as 1.61. | [optional] 

## Example

```python
from astropulse._generated.models.training_run_cost import TrainingRunCost

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingRunCost from a JSON string
training_run_cost_instance = TrainingRunCost.from_json(json)
# print the JSON string representation of the object
print(TrainingRunCost.to_json())

# convert the object into a dict
training_run_cost_dict = training_run_cost_instance.to_dict()
# create an instance of TrainingRunCost from a dict
training_run_cost_from_dict = TrainingRunCost.from_dict(training_run_cost_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


