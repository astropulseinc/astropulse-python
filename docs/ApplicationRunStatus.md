# ApplicationRunStatus


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | **str** | accelerator is the accelerators the run holds, in words, such as &#x60;8 H100 per node&#x60; or &#x60;2 nodes, 8 H100 per node&#x60;; absent for a run without one. | [optional] 
**active_seconds** | **int** | activeSeconds is the run&#39;s running time across every admission, its setup and publishing included. | [optional] 
**admitted_at** | **datetime** | admittedAt is when the run was first admitted to its resources; absent until it is. Each restart&#39;s own start is in &#x60;restarts&#x60;. | [optional] 
**artifact** | [**RunArtifact**](RunArtifact.md) | artifact is where the run saved what it produced, for a Training run its trained model; absent until the run succeeds. | [optional] 
**cancel_eligible** | **bool** | cancelEligible is whether the run can be canceled now. | [optional] 
**cancel_unavailable_reason** | **str** | cancelUnavailableReason says why the run cannot be canceled; set whenever cancelEligible is false. | [optional] 
**checkpoints** | [**RunCheckpoints**](RunCheckpoints.md) | checkpoints are what the run&#39;s checkpoints folder held when one of its nodes last stopped: while the run is pending, a listing taken since its latest attempt started; once it settled, the one its version kept. Absent when there is none, so what the folder holds is not known. | [optional] 
**completed_at** | **datetime** | completedAt is when the run finished or failed; absent until it does. | [optional] 
**conditions** | [**List[RunCondition]**](RunCondition.md) | conditions are the run&#39;s &#x60;Admitted&#x60;, &#x60;Running&#x60;, &#x60;Succeeded&#x60; and &#x60;Failed&#x60; conditions, each &#x60;Unknown&#x60; until the cluster reports the run. A version that was canceled, stopped or ended with no report shows its own end, whatever the cluster last reported. | [optional] 
**counted_restart_count** | **int** | countedRestartCount is how many of &#x60;restartCount&#x60; counted toward &#x60;maxRestarts&#x60;, as the run&#39;s JobSet counts them (&#x60;restartsCountTowardsMax&#x60;): restarts after a failure, such as the code exiting with an error or running out of memory. A restart after the cluster took a node pod away (a drain, an eviction, a preemption, a deleted node) counts none when that pod&#39;s failure ended the attempt, and a requeue is no restart of the JobSet. Absent until the cluster reports the run. | [optional] 
**duration_seconds** | **int** | durationSeconds is how long the run&#39;s code ran, summed across its restarts: the time &#x60;maxDurationSeconds&#x60; bounds. Setup before the code starts and publishing after it ends do not count. Absent until the cluster reports the run. | [optional] 
**inputs** | [**List[RunInputDownload]**](RunInputDownload.md) | inputs are the base model and dataset the run downloads, each with what it downloads of it; absent for a run that names neither. | [optional] 
**max_duration_seconds** | **int** | maxDurationSeconds is how long the run&#39;s code may run, summed across its restarts, as applied, the default included; absent when the version kept no spec. | [optional] 
**max_restarts** | **int** | maxRestarts is how many counted restarts this run may take; one more stops it and it fails. It is the version&#39;s &#x60;source.training.maxRestarts&#x60;, the default included; absent when the version kept no spec. | [optional] 
**progress** | [**RunProgress**](RunProgress.md) | progress is what the run&#39;s code reported about itself; absent until it first reports. | [optional] 
**rerun_eligible** | **bool** | rerunEligible is whether the run can be started again now. | [optional] 
**rerun_unavailable_reason** | **str** | rerunUnavailableReason says why the run cannot be started again; set whenever rerunEligible is false. | [optional] 
**restart_count** | **int** | restartCount is how many times the run started again, for any cause: after its code failed, the cluster took a node away, or it was preempted or requeued. It counts every restart, including those &#x60;restarts&#x60; lists as one. | [optional] 
**restarts** | [**List[RunRestart]**](RunRestart.md) | restarts are the times the platform saw the run start again, oldest first, at most 32, each with how far the run had come before it and where it continued from; absent when it saw none. Restarts close together can be one entry, so the list can be shorter than &#x60;restartCount&#x60;. | [optional] 
**serve_eligible** | **bool** | serveEligible is whether a Model source can serve the run&#39;s artifact now. | [optional] 
**serve_unavailable_reason** | **str** | serveUnavailableReason says why a Model source cannot serve the run&#39;s artifact; set whenever serveEligible is false. | [optional] 
**version** | **str** | version is the application version the run is, such as &#x60;v3&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.application_run_status import ApplicationRunStatus

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationRunStatus from a JSON string
application_run_status_instance = ApplicationRunStatus.from_json(json)
# print the JSON string representation of the object
print(ApplicationRunStatus.to_json())

# convert the object into a dict
application_run_status_dict = application_run_status_instance.to_dict()
# create an instance of ApplicationRunStatus from a dict
application_run_status_from_dict = ApplicationRunStatus.from_dict(application_run_status_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


