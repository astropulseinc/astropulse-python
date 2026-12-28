# ApplicationOperation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_name** | **str** | The user-facing application name. | [optional] 
**current_version** | **str** | The version deployed before the operation; for a cancel, the version canceled. | [optional] 
**kind** | [**ApplicationOperationKind**](ApplicationOperationKind.md) | What the operation does; present on a currentOperation. | [optional] 
**message** | **str** | A human-readable status message. | [optional] 
**next_actions** | **List[str]** | The label of each next step, in plain words; nextSteps has the steps themselves. | [optional] 
**next_steps** | [**List[NextStep]**](NextStep.md) | What to do next, in order; each step names the operation that takes it. | [optional] 
**operation_id** | **str** | The operation&#39;s id. On a currentOperation it stays the same while the operation runs: the version a deploy, resync or run is of, a rollback&#39;s or resume&#39;s own id, or the application&#39;s id for its delete. | [optional] 
**phase** | [**ApplicationRollbackState**](ApplicationRollbackState.md) | The application&#39;s rollback state once a rollback or resume started; absent for an operation that does not change it, such as a cancel. | [optional] 
**progress_url** | **str** | The polling/streaming endpoint for live progress. | [optional] 
**started_at** | **datetime** | When the operation started; absent when not known. Present only on a currentOperation. | [optional] 
**target_version** | **str** | The version a rollback or resume moves to, or the run a rerun starts; absent for a cancel. | [optional] 
**workflow_id** | **str** | AstroPulse&#39;s execution id for this operation. It is opaque: quote it in a support request, do not parse or store it. | [optional] 

## Example

```python
from astropulse._generated.models.application_operation import ApplicationOperation

# TODO update the JSON string below
json = "{}"
# create an instance of ApplicationOperation from a JSON string
application_operation_instance = ApplicationOperation.from_json(json)
# print the JSON string representation of the object
print(ApplicationOperation.to_json())

# convert the object into a dict
application_operation_dict = application_operation_instance.to_dict()
# create an instance of ApplicationOperation from a dict
application_operation_from_dict = ApplicationOperation.from_dict(application_operation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


