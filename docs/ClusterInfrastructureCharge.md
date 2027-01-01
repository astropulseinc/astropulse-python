# ClusterInfrastructureCharge


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency** | **str** | The ISO 4217 code for the rates and amounts. | [optional] 
**description** | **str** | What this cluster is charged for and how the quantity is determined. | [optional] 
**group** | [**ClusterCostGroup**](ClusterCostGroup.md) | The part of the cluster&#39;s cost the charge is in, as in the total&#39;s &#x60;breakdown&#x60;. | [optional] 
**hourly_max** | **str** | The charge per hour at the maximum node count, in &#x60;currency&#x60;. | [optional] 
**hourly_min** | **str** | The charge per hour at the minimum node count, in &#x60;currency&#x60;. | [optional] 
**hourly_rate** | **str** | The price of one for an hour, a decimal in &#x60;currency&#x60;; absent when the charge has no price. | [optional] 
**item** | [**ClusterInfrastructureItem**](ClusterInfrastructureItem.md) | What is charged for. | [optional] 
**monthly_max** | **str** | The charge per month at the maximum node count, in &#x60;currency&#x60;. | [optional] 
**monthly_min** | **str** | The charge per month at the minimum node count, in &#x60;currency&#x60;. | [optional] 
**monthly_rate** | **str** | The price of one for a month, a decimal in &#x60;currency&#x60;, at 730 hours a month; absent when the charge has no price. | [optional] 
**quantity** | **int** | How many units are charged at the minimum node count, when known. | [optional] 
**quantity_max** | **int** | How many are charged at the maximum node count, when different from &#x60;quantity&#x60;. | [optional] 
**read_time** | **str** | When the rate was read from &#x60;source&#x60;. | [optional] 
**source** | [**ClusterPriceSource**](ClusterPriceSource.md) | Where the rate was read. | [optional] 
**unit** | **str** | The unit &#x60;unitRate&#x60; is charged per (for example &#x60;GB&#x60;, or &#x60;disk-Mo&#x60; for a whole disk for a month). | [optional] 
**unit_rate** | **str** | The published rate per &#x60;unit&#x60; in &#x60;currency&#x60; for storage or usage-based charges. | [optional] 
**unpriced** | [**ClusterInfrastructureUnpriced**](ClusterInfrastructureUnpriced.md) | Why the charge has no &#x60;hourlyRate&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_infrastructure_charge import ClusterInfrastructureCharge

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterInfrastructureCharge from a JSON string
cluster_infrastructure_charge_instance = ClusterInfrastructureCharge.from_json(json)
# print the JSON string representation of the object
print(ClusterInfrastructureCharge.to_json())

# convert the object into a dict
cluster_infrastructure_charge_dict = cluster_infrastructure_charge_instance.to_dict()
# create an instance of ClusterInfrastructureCharge from a dict
cluster_infrastructure_charge_from_dict = ClusterInfrastructureCharge.from_dict(cluster_infrastructure_charge_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


