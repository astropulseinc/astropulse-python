# RunCheckpoints


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entries** | [**List[RunCheckpointEntry]**](RunCheckpointEntry.md) | entries are the folder&#39;s entries, at most 32: with a marker, the highest step first, then the newest; without one, the newest first. Empty when it held none. | [optional] 
**listed_at** | **datetime** | listedAt is when the folder was listed. | [optional] 
**marker** | **str** | marker is the file whose presence makes a folder in it a complete checkpoint, as the run&#39;s runtime declares it; absent when it declares none, so no entry is judged complete. | [optional] 
**message** | **str** | message is the listing in words, written by the platform: the newest complete checkpoint with its step, size and save time, then when the folder was listed and how many of its entries are complete. | [optional] 
**more_count** | **int** | moreCount is how many entries the listing left out. | [optional] 

## Example

```python
from astropulse._generated.models.run_checkpoints import RunCheckpoints

# TODO update the JSON string below
json = "{}"
# create an instance of RunCheckpoints from a JSON string
run_checkpoints_instance = RunCheckpoints.from_json(json)
# print the JSON string representation of the object
print(RunCheckpoints.to_json())

# convert the object into a dict
run_checkpoints_dict = run_checkpoints_instance.to_dict()
# create an instance of RunCheckpoints from a dict
run_checkpoints_from_dict = RunCheckpoints.from_dict(run_checkpoints_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


