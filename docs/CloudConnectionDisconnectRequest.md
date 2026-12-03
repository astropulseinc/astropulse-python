# CloudConnectionDisconnectRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**account_id** | **str** | The AWS account ID, GCP project ID or Azure subscription ID the connection is to. | 
**cluster_name** | **str** | The cluster the connection was made for. | 
**resource_group** | **str** | The Azure resource group the connection was made for; required for Azure, ignored for other clouds. | [optional] 

## Example

```python
from astropulse._generated.models.cloud_connection_disconnect_request import CloudConnectionDisconnectRequest

# TODO update the JSON string below
json = "{}"
# create an instance of CloudConnectionDisconnectRequest from a JSON string
cloud_connection_disconnect_request_instance = CloudConnectionDisconnectRequest.from_json(json)
# print the JSON string representation of the object
print(CloudConnectionDisconnectRequest.to_json())

# convert the object into a dict
cloud_connection_disconnect_request_dict = cloud_connection_disconnect_request_instance.to_dict()
# create an instance of CloudConnectionDisconnectRequest from a dict
cloud_connection_disconnect_request_from_dict = CloudConnectionDisconnectRequest.from_dict(cloud_connection_disconnect_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


