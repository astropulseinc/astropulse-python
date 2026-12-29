# Training


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**base_model** | [**TrainingInput**](TrainingInput.md) | baseModel is the model training starts from, read to &#x60;/workspace/model&#x60; before the run starts. Required when &#x60;type&#x60; is &#x60;Recipe&#x60;; otherwise, omitted, nothing is read there. | [optional] 
**container** | [**TrainingContainer**](TrainingContainer.md) | container is your own training image or code and the command that runs it, set when &#x60;type&#x60; is &#x60;Container&#x60;. | [optional] 
**dataset** | [**TrainingInput**](TrainingInput.md) | dataset is the training data, read to &#x60;/workspace/data&#x60; before the run starts. Required when &#x60;type&#x60; is &#x60;Recipe&#x60;; otherwise, omitted, nothing is read there. | [optional] 
**max_duration** | **str** | maxDuration is how long the run&#39;s code may run, summed across its restarts, before the run is stopped and fails, such as 24h, 90m or 2160h, from 1s to 8760h (365 days); reading its inputs before and publishing its model after do not count, nor does waiting for nodes, and a run stops once twice maxDuration plus 24h10m has passed since the cluster last admitted it. Omitted, a &#x60;Recipe&#x60; run takes its recipe&#39;s default and a &#x60;Container&#x60; run takes 24h. | [optional] 
**max_restarts** | **int** | maxRestarts is how many times the run may restart after a failure, such as its code exiting with an error or running out of memory, or its node running low on memory, disk or process IDs and stopping a node pod, before it is stopped and fails. A restart after the cluster took a node away (a drain, a preemption, a Spot reclaim, a lost node) counts none when that node&#39;s failure ended the attempt, but counts when another node&#39;s failure ended it first, and one after a requeue counts none. From 0 up to the model-training add-on&#39;s limit, which the dry run names; omitted, 3. | [optional] [default to 3]
**queue** | [**WorkloadQueue**](WorkloadQueue.md) | queue is the workload queue the run waits in for its resources, one the cluster&#39;s workload-queueing add-on declares. Omitted, the run is not queued. | [optional] 
**recipe** | [**TrainingRunRecipe**](TrainingRunRecipe.md) | recipe is the training method to run, such as supervised fine-tuning, and the settings you give it. Set when &#x60;type&#x60; is &#x60;Recipe&#x60;. | [optional] 
**resources** | [**TrainingResources**](TrainingResources.md) | resources is the hardware each node of the run gets and how many nodes it spans. Omitted, a recipe&#39;s resources for the base model&#39;s size; for a container, one node with no GPU. | [optional] 
**resume_from** | [**TrainingResumeFrom**](TrainingResumeFrom.md) | resumeFrom is an earlier run of this application whose whole checkpoints folder is copied into this run&#39;s &#x60;ASTRO_CHECKPOINT_DIR&#x60; before it starts, so the code&#39;s own resume logic picks the checkpoint. It needs &#x60;container.checkpointing: Resumable&#x60;, or a recipe whose &#x60;checkpointing&#x60; is &#x60;Resumable&#x60;. Omitted, the run starts fresh. | [optional] 
**tracking** | [**TrainingTracking**](TrainingTracking.md) | tracking is the experiment tracker the run reports to, one the organization has connected as an integration. Omitted, the run reports to none. | [optional] 
**type** | [**TrainingType**](TrainingType.md) | type is where the training code comes from: a recipe the cluster offers, or your own container. Only the member it names is set. | [optional] 
**workspace** | [**TrainingWorkspace**](TrainingWorkspace.md) | workspace is the volume the run keeps its inputs, checkpoints and output on. | [optional] 

## Example

```python
from astropulse._generated.models.training import Training

# TODO update the JSON string below
json = "{}"
# create an instance of Training from a JSON string
training_instance = Training.from_json(json)
# print the JSON string representation of the object
print(Training.to_json())

# convert the object into a dict
training_dict = training_instance.to_dict()
# create an instance of Training from a dict
training_from_dict = Training.from_dict(training_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


