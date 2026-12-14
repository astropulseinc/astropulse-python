# ClusterAccessTokenResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**ClusterAccessToken**](ClusterAccessToken.md) |  | [optional] 
**id** | **str** | Reserved; always omitted. | [optional] 
**message** | **str** | A short note on the result, for a person to read, when the route has one. Do not match on it. | [optional] 
**status** | **str** | The request&#39;s outcome: success or error. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_access_token_response import ClusterAccessTokenResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterAccessTokenResponse from a JSON string
cluster_access_token_response_instance = ClusterAccessTokenResponse.from_json(json)
# print the JSON string representation of the object
print(ClusterAccessTokenResponse.to_json())

# convert the object into a dict
cluster_access_token_response_dict = cluster_access_token_response_instance.to_dict()
# create an instance of ClusterAccessTokenResponse from a dict
cluster_access_token_response_from_dict = ClusterAccessTokenResponse.from_dict(cluster_access_token_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


