# AlertRuleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cooldown_days** | **int** | cooldownDays is the number of days, up to 365, before an alert about the same cluster is sent again unless it has become much worse. Omitted or 0 uses the platform&#39;s value. | [optional] 
**cost** | [**CostAlertThresholds**](CostAlertThresholds.md) | cost holds the thresholds for cost alerts; allowed only for &#x60;cost-alerts&#x60;. Omitted uses the platform&#39;s values. | [optional] 
**delivery** | [**AlertDelivery**](AlertDelivery.md) | delivery is how the organization receives the topic&#39;s alerts. Omitted uses the topic&#39;s own: &#x60;Digest&#x60; for &#x60;security-alerts&#x60;, &#x60;PerCluster&#x60; for &#x60;cost-alerts&#x60;. | [optional] 
**enabled** | **bool** | enabled reports whether the organization&#39;s alerts on the topic are turned on. | 
**vulnerability** | [**VulnerabilityAlertThresholds**](VulnerabilityAlertThresholds.md) | vulnerability holds the thresholds for security alerts; allowed only for &#x60;security-alerts&#x60;. Omitted uses the platform&#39;s values. | [optional] 

## Example

```python
from astropulse._generated.models.alert_rule_request import AlertRuleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AlertRuleRequest from a JSON string
alert_rule_request_instance = AlertRuleRequest.from_json(json)
# print the JSON string representation of the object
print(AlertRuleRequest.to_json())

# convert the object into a dict
alert_rule_request_dict = alert_rule_request_instance.to_dict()
# create an instance of AlertRuleRequest from a dict
alert_rule_request_from_dict = AlertRuleRequest.from_dict(alert_rule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


