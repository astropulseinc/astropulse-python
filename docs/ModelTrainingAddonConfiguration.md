# ModelTrainingAddonConfiguration


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**buckets** | [**List[AddonBucket]**](AddonBucket.md) | buckets are the bucket folders runs read their base model and dataset from, at most 10; &#x60;output&#x60;&#39;s bucket needs no entry. On a cluster AstroPulse created, with no &#x60;identity&#x60; set, AstroPulse creates the identity runs read and publish as, allowed only these folders and &#x60;output&#x60;&#39;s bucket. | [optional] 
**cloud_access** | [**CloudAccessMode**](CloudAccessMode.md) | cloudAccess is how a run&#39;s bucket steps sign in to private storage. Left out, it is &#x60;Identity&#x60; when &#x60;identity&#x60; is set, &#x60;Secret&#x60; when &#x60;secretRef&#x60; is set, and &#x60;None&#x60; otherwise. | [optional] 
**egress** | [**ModelTrainingAddonEgress**](ModelTrainingAddonEgress.md) | egress limits where a run&#39;s pods connect: web traffic only to &#x60;hosts&#x60;, through the add-on&#39;s egress proxy, and other traffic only to &#x60;cidrs&#x60;. The cluster must enforce network policies. Left out, a run&#39;s pods connect anywhere. | [optional] 
**execution** | [**ModelTrainingAddonExecution**](ModelTrainingAddonExecution.md) | execution is how training runs retry their steps and stop their nodes. A run restarts after its code fails up to its own &#x60;maxRestarts&#x60; times, 3 when it sets none. Left out, every setting&#39;s default. | [optional] 
**identity** | [**AddonWorkloadIdentity**](AddonWorkloadIdentity.md) | identity is the cloud identity a run&#39;s bucket steps run as: the step that publishes its model, to write to &#x60;output&#x60;&#39;s bucket, and the step that reads its base model and dataset from buckets of the identity&#39;s cloud. The training itself never runs as it. | [optional] 
**output** | [**ModelTrainingAddonOutput**](ModelTrainingAddonOutput.md) | output is where a run&#39;s model goes once the run succeeds. Left out with no &#x60;identity&#x60; set, on a cluster AstroPulse created whose cloud connection created a bucket for models, it goes to that bucket&#39;s &#x60;models&#x60; folder; otherwise it stays on the run&#39;s workspace. | [optional] 
**packages** | [**ModelTrainingAddonPackages**](ModelTrainingAddonPackages.md) | packages is where a run&#39;s nodes install the Python packages its recipe or its tracker needs before its code starts. Left out, from the add-on&#39;s default index. | [optional] 
**secret_ref** | **str** | secretRef is the name of a Secret in the add-on&#39;s namespace holding &#x60;AWS_ACCESS_KEY_ID&#x60; and &#x60;AWS_SECRET_ACCESS_KEY&#x60;, which a run&#39;s bucket steps sign in to &#x60;s3://&#x60; buckets with: the Secret the model-serving add-on takes, whose &#x60;serving.kserve.io/s3-endpoint&#x60; annotation names an S3-compatible service such as MinIO, Ceph or Cloudflare R2 in place of Amazon S3. It can&#39;t be combined with &#x60;identity&#x60;. | [optional] 
**workspace** | [**ModelTrainingAddonWorkspace**](ModelTrainingAddonWorkspace.md) | workspace is where training runs keep their files. Left out, an update keeps the storage already chosen, and a first install uses the cluster&#39;s one storage binding that outlives a node and can keep the models (a Shared one when they stay on the workspace), preferring the default storage class, or is refused, naming what to set. | [optional] 

## Example

```python
from astropulse._generated.models.model_training_addon_configuration import ModelTrainingAddonConfiguration

# TODO update the JSON string below
json = "{}"
# create an instance of ModelTrainingAddonConfiguration from a JSON string
model_training_addon_configuration_instance = ModelTrainingAddonConfiguration.from_json(json)
# print the JSON string representation of the object
print(ModelTrainingAddonConfiguration.to_json())

# convert the object into a dict
model_training_addon_configuration_dict = model_training_addon_configuration_instance.to_dict()
# create an instance of ModelTrainingAddonConfiguration from a dict
model_training_addon_configuration_from_dict = ModelTrainingAddonConfiguration.from_dict(model_training_addon_configuration_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


