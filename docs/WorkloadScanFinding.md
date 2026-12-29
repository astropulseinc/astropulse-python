# WorkloadScanFinding


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**container_count** | **int** | containerCount is how many scanned containers the workload has; more than the number of &#x60;images&#x60; when containers share an image. | [optional] 
**counts** | [**ScanFindingsSeverityCounts**](ScanFindingsSeverityCounts.md) | counts are the vulnerabilities in the workload by severity: the sum of &#x60;images[].counts&#x60;, each image counted once however many containers run it. | [optional] 
**images** | [**List[ImageScanFinding]**](ImageScanFinding.md) | images are the vulnerabilities in each of the workload&#39;s images; absent when no per-image result is available. | [optional] 
**kind** | [**WorkloadKind**](WorkloadKind.md) | kind is the kind of Kubernetes object that runs the workload; absent for one the API does not define. | [optional] 
**name** | **str** | name is the name of the workload. | [optional] 
**namespace** | **str** | namespace is the namespace the workload runs in. | [optional] 
**not_scanned** | [**List[ScanFindingsImageNotScanned]**](ScanFindingsImageNotScanned.md) | notScanned are the workload&#39;s images with no scan result, and why; &#x60;counts&#x60; leave them out, so their vulnerabilities are unknown, not zero. The first workload of an application also names the images of its workloads that have no result at all. Absent when every image has a result. | [optional] 
**owner** | [**ScanFindingOwner**](ScanFindingOwner.md) | owner is the application or add-on the workload belongs to; absent when it belongs to neither. | [optional] 

## Example

```python
from astropulse._generated.models.workload_scan_finding import WorkloadScanFinding

# TODO update the JSON string below
json = "{}"
# create an instance of WorkloadScanFinding from a JSON string
workload_scan_finding_instance = WorkloadScanFinding.from_json(json)
# print the JSON string representation of the object
print(WorkloadScanFinding.to_json())

# convert the object into a dict
workload_scan_finding_dict = workload_scan_finding_instance.to_dict()
# create an instance of WorkloadScanFinding from a dict
workload_scan_finding_from_dict = WorkloadScanFinding.from_dict(workload_scan_finding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


