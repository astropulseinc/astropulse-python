# NotificationDefaultTopic


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channels** | [**List[NotificationChannelType]**](NotificationChannelType.md) | channels is the channels notifications on the topic are delivered through. | [optional] 
**topic** | [**NotificationTopic**](NotificationTopic.md) | topic is the notification topic. | [optional] 

## Example

```python
from astropulse._generated.models.notification_default_topic import NotificationDefaultTopic

# TODO update the JSON string below
json = "{}"
# create an instance of NotificationDefaultTopic from a JSON string
notification_default_topic_instance = NotificationDefaultTopic.from_json(json)
# print the JSON string representation of the object
print(NotificationDefaultTopic.to_json())

# convert the object into a dict
notification_default_topic_dict = notification_default_topic_instance.to_dict()
# create an instance of NotificationDefaultTopic from a dict
notification_default_topic_from_dict = NotificationDefaultTopic.from_dict(notification_default_topic_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


