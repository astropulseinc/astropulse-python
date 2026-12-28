# ModelResources


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accelerator** | [**ModelAccelerator**](ModelAccelerator.md) | The accelerator one replica needs, named the way the cluster&#39;s node groups name theirs. | [optional] 
**cpu** | **str** | The CPU budget for one replica, as a Kubernetes quantity (\&quot;2\&quot;, \&quot;500m\&quot;). Left unset, a generative model gets 3 per GPU on GPUs and 3 on CPU, and any other model its serving runtime&#39;s default, 1 for the predictive runtimes. It matters most for CPU inference, where the runtime&#39;s throughput is the core count. | [optional] 
**instance_types** | **List[str]** | The machine types a replica on CPU may run on, by the node.kubernetes.io/instance-type label of their nodes, at most 16. Left unset, a generative model on CPU runs on machines whose CPU has AVX-512, which vLLM&#39;s full CPU kernels need, and any other model wherever it fits. A GPU replica&#39;s machines follow its accelerator. | [optional] 
**memory** | **str** | The memory limit for one replica, as a Kubernetes quantity (\&quot;4Gi\&quot;). Defaults to 6Gi for a generative model on AstroPulse&#39;s vLLM on CPU, 4Gi on any other runtime on CPU, 8Gi on a GPU, and 2Gi for a predictive model; raise it when a replica runs out of memory. | [optional] 
**shared_memory** | **str** | The replica&#39;s /dev/shm, a memory-backed volume, as a Kubernetes quantity (\&quot;8Gi\&quot;). Defaults to half the memory on a replica with more than one GPU, whose GPUs share data through it, and none otherwise. It counts against memory. | [optional] 

## Example

```python
from astropulse._generated.models.model_resources import ModelResources

# TODO update the JSON string below
json = "{}"
# create an instance of ModelResources from a JSON string
model_resources_instance = ModelResources.from_json(json)
# print the JSON string representation of the object
print(ModelResources.to_json())

# convert the object into a dict
model_resources_dict = model_resources_instance.to_dict()
# create an instance of ModelResources from a dict
model_resources_from_dict = ModelResources.from_dict(model_resources_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


