# AlertRuleResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**AlertRule**](AlertRule.md) | data is the organization&#39;s rule for the alert topic. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.alert_rule_response import AlertRuleResponse

# TODO update the JSON string below
json = "{}"
# create an instance of AlertRuleResponse from a JSON string
alert_rule_response_instance = AlertRuleResponse.from_json(json)
# print the JSON string representation of the object
print(AlertRuleResponse.to_json())

# convert the object into a dict
alert_rule_response_dict = alert_rule_response_instance.to_dict()
# create an instance of AlertRuleResponse from a dict
alert_rule_response_from_dict = AlertRuleResponse.from_dict(alert_rule_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


