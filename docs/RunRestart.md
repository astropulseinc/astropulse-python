# RunRestart


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**continued_from_percent** | **int** | continuedFromPercent is the first percent done above 0 the run&#39;s code reported after the restart, where it went on from; absent until the cluster reports it. | [optional] 
**continued_from_step** | **int** | continuedFromStep is the step of the checkpoint the run went on from; absent until the code reports it came at least that far, for a run that starts from its first step again, and when it is not known. | [optional] 
**message** | **str** | message is the restart in words, written by the platform: how far the run had come either side, then why the attempt before it ended and whether that counts toward &#x60;maxRestarts&#x60;, such as &#x60;Restarted at 42%; continued from 40%. The cluster took a node of the run away, which does not count toward maxRestarts.&#x60; after a node was taken away. | [optional] 
**restarted_at_percent** | **int** | restartedAtPercent is the last percent done the run&#39;s code reported before the restart; absent when it reported none. | [optional] 
**restarted_at_step** | **int** | restartedAtStep is the last training step known before the restart, the checkpoint saved at or after the last percent the code reported; absent when no such checkpoint, or not how many steps the run trains for, is known. | [optional] 
**started_at** | **datetime** | startedAt is when the restarted run&#39;s nodes had all started, the attempt&#39;s own start; the run&#39;s first admission is &#x60;admittedAt&#x60;. | [optional] 

## Example

```python
from astropulse._generated.models.run_restart import RunRestart

# TODO update the JSON string below
json = "{}"
# create an instance of RunRestart from a JSON string
run_restart_instance = RunRestart.from_json(json)
# print the JSON string representation of the object
print(RunRestart.to_json())

# convert the object into a dict
run_restart_dict = run_restart_instance.to_dict()
# create an instance of RunRestart from a dict
run_restart_from_dict = RunRestart.from_dict(run_restart_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


