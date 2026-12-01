# ScanFindingsImageNotScanned


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**image** | **str** | image is the image reference as the workload runs it. | [optional] 
**message** | **str** | message says why the image has no result and what to change. | [optional] 
**reason** | [**ScanFindingsNoResultReason**](ScanFindingsNoResultReason.md) | reason is why the image has no result. | [optional] 

## Example

```python
from astropulse._generated.models.scan_findings_image_not_scanned import ScanFindingsImageNotScanned

# TODO update the JSON string below
json = "{}"
# create an instance of ScanFindingsImageNotScanned from a JSON string
scan_findings_image_not_scanned_instance = ScanFindingsImageNotScanned.from_json(json)
# print the JSON string representation of the object
print(ScanFindingsImageNotScanned.to_json())

# convert the object into a dict
scan_findings_image_not_scanned_dict = scan_findings_image_not_scanned_instance.to_dict()
# create an instance of ScanFindingsImageNotScanned from a dict
scan_findings_image_not_scanned_from_dict = ScanFindingsImageNotScanned.from_dict(scan_findings_image_not_scanned_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


