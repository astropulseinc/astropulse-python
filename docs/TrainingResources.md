# TrainingResources


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | [**TrainingAccelerator**](TrainingAccelerator.md) | accelerator is the accelerator each node of the run needs. Omitted, the run takes no GPU. | [optional] 
**cpu** | **str** | cpu is each node&#39;s CPU, as a Kubernetes quantity such as &#x60;8&#x60; or &#x60;500m&#x60;. Omitted, a Recipe run&#39;s recipe default for its base model&#39;s size, else 3 per GPU, else 2. A run without GPUs on a PyTorch runtime starts one process per node, computing on as many threads as the node&#39;s whole cores (&#x60;OMP_NUM_THREADS&#x60;, which &#x60;container.env&#x60; may set). | [optional] 
**memory** | **str** | memory is each node&#39;s memory, as a Kubernetes quantity such as &#x60;64Gi&#x60;; half of it is the node&#39;s &#x60;/dev/shm&#x60; unless &#x60;sharedMemory&#x60; is set. Omitted, a Recipe run&#39;s recipe default for its base model&#39;s size, else 8Gi per GPU, else 8Gi. | [optional] 
**node_count** | **int** | nodeCount is how many nodes the run spans, at least 1. Omitted, 1. | [optional] [default to 1]
**processes_per_node** | **int** | processesPerNode is how many training processes each node of a container run starts, at least 1, read by a PyTorch runtime such as &#x60;astro-pytorch&#x60;; a JAX runtime starts one per node. Omitted, one per GPU on a node with GPUs, as PyTorch&#39;s distributed training runs, and 1 on a node without: that one process trains on every core the node is given (&#x60;OMP_NUM_THREADS&#x60;), where one process per core would each load the whole model. A recipe sets its own. | [optional] 
**shared_memory** | **str** | sharedMemory is each node&#39;s /dev/shm, a memory-backed volume, as a Kubernetes quantity such as &#x60;16Gi&#x60;. Omitted, half of memory, for the data loader&#39;s workers and the GPUs&#39; collectives; it counts against memory. | [optional] 

## Example

```python
from astropulse._generated.models.training_resources import TrainingResources

# TODO update the JSON string below
json = "{}"
# create an instance of TrainingResources from a JSON string
training_resources_instance = TrainingResources.from_json(json)
# print the JSON string representation of the object
print(TrainingResources.to_json())

# convert the object into a dict
training_resources_dict = training_resources_instance.to_dict()
# create an instance of TrainingResources from a dict
training_resources_from_dict = TrainingResources.from_dict(training_resources_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


