# StreamMessage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | **object** | The message&#39;s content, whose shape depends on the type. | [optional] 
**error** | [**StreamError**](StreamError.md) | The error, on a message whose type is error; data carries the same. | [optional] 
**metadata** | **Dict[str, object]** | The envelope&#39;s version and the message&#39;s request ID. An application status stream adds status, statusTone, displayStatus, statusReason, statusNotice, notices and run, each the application&#39;s own field of that name, and notServing, why a running application does not serve; it sends no currentOperation. | [optional] 
**notice** | [**StreamError**](StreamError.md) | The notice, on a message whose type is notice; data carries the same. | [optional] 
**timestamp** | **str** | When the server sent the message, in UTC. | [optional] 
**type** | [**StreamMessageType**](StreamMessageType.md) | What the message is; it says what the data holds. | [optional] 

## Example

```python
from astropulse._generated.models.stream_message import StreamMessage

# TODO update the JSON string below
json = "{}"
# create an instance of StreamMessage from a JSON string
stream_message_instance = StreamMessage.from_json(json)
# print the JSON string representation of the object
print(StreamMessage.to_json())

# convert the object into a dict
stream_message_dict = stream_message_instance.to_dict()
# create an instance of StreamMessage from a dict
stream_message_from_dict = StreamMessage.from_dict(stream_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


