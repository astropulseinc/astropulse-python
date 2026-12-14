# AlertRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**configuration** | [**List[AddonConfigurationField]**](AddonConfigurationField.md) | configuration is what a request for this topic sets, flattened to dotted paths, each with its label, help and bounds. | [optional] 
**cooldown_days** | **int** | cooldownDays is the number of days before an alert about the same cluster is sent again, unless it has become much worse. | [optional] 
**cost** | [**CostAlertThresholds**](CostAlertThresholds.md) | cost holds the thresholds for cost alerts, present when &#x60;topic&#x60; is &#x60;cost-alerts&#x60;. | [optional] 
**delivery** | [**AlertDelivery**](AlertDelivery.md) | delivery is how the organization receives the topic&#39;s alerts. | [optional] 
**enabled** | **bool** | enabled reports whether the organization&#39;s alerts on the topic are turned on. | [optional] 
**topic** | [**NotificationTopic**](NotificationTopic.md) | topic is the alert topic the rule applies to: &#x60;security-alerts&#x60; or &#x60;cost-alerts&#x60;. | [optional] 
**update_time** | **str** | updateTime is when the organization last changed the rule; absent while it uses the platform&#39;s values. | [optional] 
**vulnerability** | [**VulnerabilityAlertThresholds**](VulnerabilityAlertThresholds.md) | vulnerability holds the thresholds for security alerts, present when &#x60;topic&#x60; is &#x60;security-alerts&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.alert_rule import AlertRule

# TODO update the JSON string below
json = "{}"
# create an instance of AlertRule from a JSON string
alert_rule_instance = AlertRule.from_json(json)
# print the JSON string representation of the object
print(AlertRule.to_json())

# convert the object into a dict
alert_rule_dict = alert_rule_instance.to_dict()
# create an instance of AlertRule from a dict
alert_rule_from_dict = AlertRule.from_dict(alert_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


