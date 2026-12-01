# ClusterScanFindingsSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**age_seconds** | **int** | ageSeconds is how long ago the scan completed, in seconds, as of this read; absent when there are no results. | [optional] 
**cluster_name** | **str** | clusterName is the cluster the results are for. | [optional] 
**no_result** | [**List[ScanFindingsNoResult]**](ScanFindingsNoResult.md) | noResult lists each application and installed add-on on the cluster with no scan result, with the reason; absent when there are no results. | [optional] 
**notes** | **List[str]** | notes are sentences on what the results leave out, such as findings a platform policy excludes; absent when there is nothing to say. | [optional] 
**notice** | [**Notice**](Notice.md) | notice says why the cluster has no results and what to do, with code &#x60;ScannerNotInstalled&#x60;, &#x60;NothingToScan&#x60;, &#x60;ImagesNotScannable&#x60;, &#x60;ScanPending&#x60; or &#x60;ScanOverdue&#x60;; absent when there are results. | [optional] 
**received_at** | **str** | receivedAt is when AstroPulse received the results; absent when there are no results. | [optional] 
**reported_at** | **str** | reportedAt is when the scan completed; absent when there are no results. | [optional] 
**unscanned_images** | [**List[ScanFindingsUnscannedImages]**](ScanFindingsUnscannedImages.md) | unscannedImages are the images that could not be scanned, grouped by reason; absent when every image was scanned. | [optional] 
**workloads** | [**List[WorkloadScanFinding]**](WorkloadScanFinding.md) | workloads are the scanned workloads with their severity counts; absent when there are no results. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_scan_findings_summary import ClusterScanFindingsSummary

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterScanFindingsSummary from a JSON string
cluster_scan_findings_summary_instance = ClusterScanFindingsSummary.from_json(json)
# print the JSON string representation of the object
print(ClusterScanFindingsSummary.to_json())

# convert the object into a dict
cluster_scan_findings_summary_dict = cluster_scan_findings_summary_instance.to_dict()
# create an instance of ClusterScanFindingsSummary from a dict
cluster_scan_findings_summary_from_dict = ClusterScanFindingsSummary.from_dict(cluster_scan_findings_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


