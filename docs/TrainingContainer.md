# TrainingContainer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**args** | **List[str]** | args are the arguments passed to &#x60;command&#x60;. | [optional] 
**checkpointing** | [**TrainingCheckpointing**](TrainingCheckpointing.md) | checkpointing says what the code does with the checkpoint directory in &#x60;ASTRO_CHECKPOINT_DIR&#x60;. &#x60;Spot&#x60; capacity needs &#x60;Resumable&#x60;. Omitted, &#x60;RestartOnly&#x60;. | [optional] 
**code** | [**TrainingCode**](TrainingCode.md) | code is a Git repository the built-in runtime checks out before the run starts; the run sees its &#x60;path&#x60; at &#x60;/workspace/code&#x60; and runs its command there. A private repository is read through the organization&#39;s GitHub integration. | [optional] 
**command** | **List[str]** | command is what the run executes, one entry for each word, such as &#x60;torchrun&#x60;, then &#x60;train.py&#x60;. Omitted, the runtime&#39;s own command when it sets one, else the image&#39;s Entrypoint and Cmd, which the cluster reads at apply. When it exits with code 42, or writes a reason to the file &#x60;ASTRO_NO_RETRY_FILE&#x60; names, the run fails at once and is not restarted: do so when a retry cannot succeed, such as for unreadable data. It runs under the platform&#39;s node launcher, which installs the run&#39;s tracker client first. | [optional] 
**env** | [**List[TrainingEnvVar]**](TrainingEnvVar.md) | env are plain environment variables set on every node of the run. Their values are stored in plain records and shown in the application&#39;s history: a credential reaches a run only through the organization&#39;s integrations. | [optional] 
**files** | [**List[TrainingFile]**](TrainingFile.md) | files are small files mounted under &#x60;/config&#x60;, 64 KiB in all. | [optional] 
**image** | **str** | image is the training image, as a container image reference with a tag (&#x60;registry.example.com/ml/train:2.1&#x60;) or a digest (&#x60;@sha256:&lt;digest&gt;&#x60;). Omitted, the runtime&#39;s own image runs &#x60;code&#x60;. | [optional] 
**runtime** | **str** | runtime is the training runtime that runs the code: the built-in PyTorch runtime, &#x60;astro-pytorch&#x60;, the built-in JAX runtime, &#x60;astro-jax&#x60;, or one the cluster reports, as the cluster&#39;s model-training add-on lists them in &#x60;modelTraining.runtimes&#x60;. Omitted, the built-in one. | [optional] [default to 'astro-pytorch']

## Example

```python
from astropulse._generated.models.training_container import TrainingContainer

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingContainer from a JSON string
training_container_instance = TrainingContainer.from_json(json)
# print the JSON string representation of the object
print(TrainingContainer.to_json())

# convert the object into a dict
training_container_dict = training_container_instance.to_dict()
# create an instance of TrainingContainer from a dict
training_container_from_dict = TrainingContainer.from_dict(training_container_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


