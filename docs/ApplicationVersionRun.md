# ApplicationVersionRun


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**artifact** | [**RunArtifact**](RunArtifact.md) | artifact is where the run saved what it produced, for a Training run its trained model or adapter; absent when it has none to serve, and &#x60;serveUnavailableReason&#x60; says why. | [optional] 
**checkpoints** | [**RunCheckpoints**](RunCheckpoints.md) | checkpoints are what the run&#39;s checkpoints folder held when one of its nodes last stopped before the version settled; absent when its cluster reported no listing taken since the run&#39;s latest attempt started (as for a run canceled, or stopped for its running time, while it ran), so what the folder held is not known, and once the run&#39;s folder is no longer kept. | [optional] 
**serve_eligible** | **bool** | serveEligible is whether a Model source can serve the run&#39;s artifact now. | [optional] 
**serve_unavailable_reason** | **str** | serveUnavailableReason says why a Model source cannot serve the run&#39;s artifact; set whenever serveEligible is false. | [optional] 

## Example

```python
from astropulse._generated.models.application_version_run import ApplicationVersionRun

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationVersionRun from a JSON string
application_version_run_instance = ApplicationVersionRun.from_json(json)
# print the JSON string representation of the object
print(ApplicationVersionRun.to_json())

# convert the object into a dict
application_version_run_dict = application_version_run_instance.to_dict()
# create an instance of ApplicationVersionRun from a dict
application_version_run_from_dict = ApplicationVersionRun.from_dict(application_version_run_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


