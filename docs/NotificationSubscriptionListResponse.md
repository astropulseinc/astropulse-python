# NotificationSubscriptionListResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[NotificationSubscription]**](NotificationSubscription.md) |  | [optional] 
**default_on** | [**List[NotificationDefaultTopic]**](NotificationDefaultTopic.md) | defaultOn is the topics on for the organization by default because it stores no subscription to them, with the channels they are delivered through; a topic leaves it once a subscription to it is stored, on or off. | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.notification_subscription_list_response import NotificationSubscriptionListResponse

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationSubscriptionListResponse from a JSON string
notification_subscription_list_response_instance = NotificationSubscriptionListResponse.from_json(json)
# print the JSON string representation of the object
print(NotificationSubscriptionListResponse.to_json())

# convert the object into a dict
notification_subscription_list_response_dict = notification_subscription_list_response_instance.to_dict()
# create an instance of NotificationSubscriptionListResponse from a dict
notification_subscription_list_response_from_dict = NotificationSubscriptionListResponse.from_dict(notification_subscription_list_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


