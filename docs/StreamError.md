# StreamError


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**code** | [**ErrorReason**](ErrorReason.md) | What went wrong, or for a notice, what it is about. | [optional] 
**message** | **str** | What happened, in words for a person to read. | [optional] 
**reason** | [**ErrorReason**](ErrorReason.md) | The cause of the error, such as ClusterUnreachable when the cluster could not be reached. Empty when no cause is known. | [optional] 
**severity** | [**NoticeSeverity**](NoticeSeverity.md) | How much the notice matters; absent when the message carries none. | [optional] 

## Example

```python
from astropulse._generated.models.stream_error import StreamError

# TODO update the JSON string below
json = "{}"
# create an instance of StreamError from a JSON string
stream_error_instance = StreamError.from_json(json)
# print the JSON string representation of the object
print(StreamError.to_json())

# convert the object into a dict
stream_error_dict = stream_error_instance.to_dict()
# create an instance of StreamError from a dict
stream_error_from_dict = StreamError.from_dict(stream_error_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


