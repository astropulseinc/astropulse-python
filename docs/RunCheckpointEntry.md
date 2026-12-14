# RunCheckpointEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**complete** | **bool** | complete reports whether it is a folder holding the marker; absent when the run&#39;s runtime declares no marker. A complete folder with a step is a checkpoint a resumed run continues from. | [optional] 
**name** | **str** | name is the entry&#39;s name in the folder. | [optional] 
**saved_at** | **datetime** | savedAt is when it was saved: when its marker was written for a complete checkpoint, else when the entry last changed. | [optional] 
**size_bytes** | **int** | sizeBytes is what it holds on the workspace; absent for an entry the listing did not size, past the first 8 it lists. | [optional] 
**step** | **int** | step is N in a name checkpoint-N, as Hugging Face Transformers names its checkpoints, with a marker; absent otherwise. | [optional] 

## Example

```python
from astropulse._generated.models.run_checkpoint_entry import RunCheckpointEntry

# TODO update the JSON string below
json = "{}"
# create an instance of RunCheckpointEntry from a JSON string
run_checkpoint_entry_instance = RunCheckpointEntry.from_json(json)
# print the JSON string representation of the object
print(RunCheckpointEntry.to_json())

# convert the object into a dict
run_checkpoint_entry_dict = run_checkpoint_entry_instance.to_dict()
# create an instance of RunCheckpointEntry from a dict
run_checkpoint_entry_from_dict = RunCheckpointEntry.from_dict(run_checkpoint_entry_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


