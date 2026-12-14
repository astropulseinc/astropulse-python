# NotificationIntegrationConfigRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**addresses** | **List[str]** | addresses is the email recipients of an email integration. | [optional] 
**bot_token_ref** | **str** | botTokenRef is the bot token of a Slack app installation. | [optional] 
**channel** | **str** | channel is the Slack channel notifications are posted to. | [optional] 
**enabled** | **bool** | enabled says whether the delivery channel is enabled. | [optional] 
**installed_by** | **List[str]** | installedBy is the users who installed the Slack app. | [optional] 
**type** | [**SlackConfigType**](SlackConfigType.md) | type is how a Slack integration is connected; a Slack app is refused. | [optional] 
**webhook_url** | **str** | webhookUrl is the Slack incoming webhook URL. Leave it out, or send back the masked URL, to keep the saved one. | [optional] 
**workspace_id** | **str** | workspaceId is the Slack workspace of an app installation. | [optional] 

## Example

```python
from astropulse._generated.models.notification_integration_config_request import NotificationIntegrationConfigRequest

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationIntegrationConfigRequest from a JSON string
notification_integration_config_request_instance = NotificationIntegrationConfigRequest.from_json(json)
# print the JSON string representation of the object
print(NotificationIntegrationConfigRequest.to_json())

# convert the object into a dict
notification_integration_config_request_dict = notification_integration_config_request_instance.to_dict()
# create an instance of NotificationIntegrationConfigRequest from a dict
notification_integration_config_request_from_dict = NotificationIntegrationConfigRequest.from_dict(notification_integration_config_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


