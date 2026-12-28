# RunProgress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**estimated_remaining_seconds** | **int** | estimatedRemainingSeconds is how long the code expects the run still to take; absent when it does not say. | [optional] 
**first_updated_at** | **datetime** | firstUpdatedAt is when the run first reported progress; minus &#x60;admittedAt&#x60;, it is how long the run took to start. Absent until the run reports progress. | [optional] 
**metrics** | [**List[RunMetric]**](RunMetric.md) | metrics are the latest values the code reports, by the names it gives them, such as &#x60;loss&#x60;; at most 16. | [optional] 
**percent** | **int** | percent is how much of the run is done, from 0 to 100; absent when the code does not say. | [optional] 
**step** | **int** | step is the training step the run is at, of &#x60;totalSteps&#x60;; after a restart the last one before it, until the run trains again. Absent when the code reports none or more than &#x60;totalSteps&#x60;, and once it reports 100 percent. | [optional] 
**updated_at** | **datetime** | updatedAt is when the code last reported; absent when the latest report of the run carries no progress. | [optional] 

## Example

```python
from astropulse._generated.models.run_progress import RunProgress

# TODO update the JSON string below
json = "{}"
# create an instance of RunProgress from a JSON string
run_progress_instance = RunProgress.from_json(json)
# print the JSON string representation of the object
print(RunProgress.to_json())

# convert the object into a dict
run_progress_dict = run_progress_instance.to_dict()
# create an instance of RunProgress from a dict
run_progress_from_dict = RunProgress.from_dict(run_progress_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


