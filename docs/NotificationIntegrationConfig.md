# NotificationIntegrationConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**addresses** | **List[str]** | addresses lists the email recipients of an email integration. | [optional] 
**bot_token_ref** | **str** | botTokenRef names the bot token of a Slack app installation. | [optional] 
**channel** | **str** | channel is the Slack channel notifications are posted to. | [optional] 
**enabled** | **bool** | enabled reports whether the delivery channel is enabled. | [optional] 
**installed_by** | **List[str]** | installedBy lists the users who installed the Slack app. | [optional] 
**type** | [**SlackConfigType**](SlackConfigType.md) | type is how a Slack integration is connected. | [optional] 
**webhook_configured** | **bool** | webhookConfigured reports whether a Slack webhook URL is saved for this channel. The saved URL is never returned in full. | [optional] 
**webhook_url** | **str** | webhookUrl is the saved Slack webhook URL with its secret part replaced by asterisks. To keep the saved URL, leave this field out or send it back unchanged; to change it, send a complete new URL. | [optional] 
**workspace_id** | **str** | workspaceId is the Slack workspace of an app installation. | [optional] 

## Example

```python
from astropulse._generated.models.notification_integration_config import NotificationIntegrationConfig

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationIntegrationConfig from a JSON string
notification_integration_config_instance = NotificationIntegrationConfig.from_json(json)
# print the JSON string representation of the object
print(NotificationIntegrationConfig.to_json())

# convert the object into a dict
notification_integration_config_dict = notification_integration_config_instance.to_dict()
# create an instance of NotificationIntegrationConfig from a dict
notification_integration_config_from_dict = NotificationIntegrationConfig.from_dict(notification_integration_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


