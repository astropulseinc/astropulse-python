# EndpointStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allowed_origins** | [**List[EndpointOrigin]**](EndpointOrigin.md) | allowedOrigins is the websites whose pages can call the endpoint from a browser, each with where it comes from. Reported only while URL is reported. | [optional] 
**application** | **str** | application is the application the endpoint serves. | [optional] 
**cluster** | **str** | cluster is the cluster the application runs on. | [optional] 
**desired_state** | [**EndpointDesiredState**](EndpointDesiredState.md) | desiredState says whether the endpoint is meant to be open or closed. | [optional] 
**dns** | [**EndpointDNSObservation**](EndpointDNSObservation.md) | dns is what AstroPulse observed of the endpoint&#39;s hostname: whether it resolves, and whether that is the address the cluster&#39;s gateway publishes. Only reported while URL is reported. | [optional] 
**generation** | **int** | generation is the endpoint&#39;s version; send it back on close or reopen so a concurrent change is refused instead of overwritten. | [optional] 
**message** | **str** | message says in plain words why the endpoint is Pending or in Error, or on Ready what a caller must send, how far its address was checked and any warning about it. | [optional] 
**notices** | [**List[Notice]**](Notice.md) | notices is what to do about the endpoint&#39;s state, each with its next step. | [optional] 
**observed_at** | **str** | observedAt is when the cluster last reported the endpoint&#39;s phase. | [optional] 
**phase** | [**EndpointPhase**](EndpointPhase.md) | phase is the cluster&#39;s latest report for the endpoint while it is fresh, and Pending otherwise; Ready only once a probe was refused. | [optional] 
**policy** | **str** | policy is the access policy that decides who may call the endpoint. | [optional] 
**policy_revision** | **int** | policyRevision is the revision of that policy the endpoint is set to enforce. | [optional] 
**probe** | [**EndpointProbe**](EndpointProbe.md) | probe is the last check that the endpoint refuses an unauthenticated request; absent until one has run. | [optional] 
**url** | **str** | url is the address to call. It is shown while the endpoint is open and Ready, and is empty otherwise; message says how far the address was checked. | [optional] 

## Example

```python
from astropulse._generated.models.endpoint_status import EndpointStatus

# TODO update the JSON string below
json = "{}"
# create an instance of EndpointStatus from a JSON string
endpoint_status_instance = EndpointStatus.from_json(json)
# print the JSON string representation of the object
print(EndpointStatus.to_json())

# convert the object into a dict
endpoint_status_dict = endpoint_status_instance.to_dict()
# create an instance of EndpointStatus from a dict
endpoint_status_from_dict = EndpointStatus.from_dict(endpoint_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


