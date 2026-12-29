# RunArtifact


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**adapter_rank** | **int** | adapterRank is an adapter&#39;s LoRA rank r, as the adapter records it, which a Model source serving it needs serving.maxAdapterRank to hold; absent for a model, or when it could not be read. | [optional] 
**size_bytes** | **int** | sizeBytes is how much disk a model the run saved takes, in bytes, as its publish step measured it; absent for an adapter, or when the run did not report it. | [optional] 
**type** | [**RunArtifactType**](RunArtifactType.md) | type is what the artifact holds: a model a Model source serves, or an adapter, which loads only on its base model; absent when the run&#39;s cluster could not read which it is. | [optional] 
**uri** | **str** | uri is where the artifact was saved, as a URI a Model source&#39;s &#x60;uri&#x60; accepts: on the run&#39;s workspace, such as &#x60;pvc://ranker-7f3a9c-workspace/runs/v3/output&#x60;, served only in the same namespace on the same cluster; or published to a bucket folder, such as &#x60;s3://models/runs/ranker-lzx3k9a1q2/v3/&#x60;, served from any cluster. | [optional] 

## Example

```python
from astropulse._generated.models.run_artifact import RunArtifact

# TODO update the JSON string below
json = "{}"
# create an instance of RunArtifact from a JSON string
run_artifact_instance = RunArtifact.from_json(json)
# print the JSON string representation of the object
print(RunArtifact.to_json())

# convert the object into a dict
run_artifact_dict = run_artifact_instance.to_dict()
# create an instance of RunArtifact from a dict
run_artifact_from_dict = RunArtifact.from_dict(run_artifact_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


