# NotificationIntegration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel** | [**NotificationChannelType**](NotificationChannelType.md) | channel is the channel notifications are delivered through. | [optional] 
**config** | [**NotificationIntegrationConfig**](NotificationIntegrationConfig.md) | config is the channel&#39;s delivery settings; absent until the channel is configured. | [optional] 
**created_at** | **str** | createdAt is when the integration was first configured. | [optional] 
**enabled** | **bool** | enabled reports whether notifications are delivered through this channel. | [optional] 
**id** | **str** | id is the identifier of the integration. | [optional] 
**org_id** | **str** | orgId is the organization the integration belongs to. | [optional] 
**updated_at** | **str** | updatedAt is when the integration was last changed. | [optional] 

## Example

```python
from astropulse._generated.models.notification_integration import NotificationIntegration

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationIntegration from a JSON string
notification_integration_instance = NotificationIntegration.from_json(json)
# print the JSON string representation of the object
print(NotificationIntegration.to_json())

# convert the object into a dict
notification_integration_dict = notification_integration_instance.to_dict()
# create an instance of NotificationIntegration from a dict
notification_integration_from_dict = NotificationIntegration.from_dict(notification_integration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


