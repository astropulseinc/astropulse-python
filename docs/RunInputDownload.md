# RunInputDownload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_field** | **str** | field is the spec field that names the input, such as &#x60;source.training.dataset.uri&#x60;. | [optional] 
**fingerprint** | **str** | fingerprint identifies the bucket files the run copied, &#x60;sha256:&#x60; and the digest of their sorted listing (path, size, and MD5 or modification time); absent for a Hugging Face input, and until the cluster reports it. | [optional] 
**git_commit_sha** | **str** | gitCommitSha is the commit of the Hugging Face repository the run downloads, in full hex: the one the cluster reported, else the one AstroPulse resolved when the version was applied. Absent for an input read from elsewhere, and while neither is known. | [optional] 
**label** | **str** | label is the field&#39;s label, as the source&#39;s form shows it, such as &#x60;Base model&#x60;; absent when the form shows none. | [optional] 
**value** | **str** | value is where the input is read from, as the spec writes it, such as &#x60;hf://Qwen/Qwen3-0.6B&#x60; or &#x60;s3://acme-data/support/&#x60;, with any credential in it masked. | [optional] 

## Example

```python
from astropulse._generated.models.run_input_download import RunInputDownload

# TODO update the JSON string below
json = "{}"
# create an instance of RunInputDownload from a JSON string
run_input_download_instance = RunInputDownload.from_json(json)
# print the JSON string representation of the object
print(RunInputDownload.to_json())

# convert the object into a dict
run_input_download_dict = run_input_download_instance.to_dict()
# create an instance of RunInputDownload from a dict
run_input_download_from_dict = RunInputDownload.from_dict(run_input_download_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


