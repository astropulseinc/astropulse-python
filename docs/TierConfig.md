# TierConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**container** | [**Container**](Container.md) | container is the fewest and most replicas the tier runs. | [optional] 
**horizontal_auto_scaling** | [**HPA**](HPA.md) | HPA is how the replica count scales with load. | [optional] 
**id** | **str** | id identifies the tier. | [optional] 
**multi_zone_deployment** | **bool** | multiZoneDeployment is true when replicas are spread across the cluster&#39;s zones. | [optional] 
**name** | **str** | name is the tier&#39;s name. | [optional] 
**org_id** | **str** | orgId is the organization the tier belongs to. | [optional] 
**placement_preference** | [**AffinityType**](AffinityType.md) | placementPreference is how strictly replicas are kept on separate nodes. | [optional] 
**priority_level** | [**PriorityClassType**](PriorityClassType.md) | priorityLevel is the priority class the application&#39;s pods run with. | [optional] 
**resources** | [**ResourceRequirements**](ResourceRequirements.md) | resources is the CPU and memory each replica requests and is limited to. | [optional] 
**vertical_auto_scaling** | [**VPA**](VPA.md) | VPA is how each replica&#39;s CPU and memory requests are adjusted to its use. | [optional] 

## Example

```python
from astropulse._generated.models.tier_config import TierConfig

# TODO update the JSON string below
json = "{}"
# create an instance of TierConfig from a JSON string
tier_config_instance = TierConfig.from_json(json)
# print the JSON string representation of the object
print(TierConfig.to_json())

# convert the object into a dict
tier_config_dict = tier_config_instance.to_dict()
# create an instance of TierConfig from a dict
tier_config_from_dict = TierConfig.from_dict(tier_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


