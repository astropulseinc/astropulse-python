# ImageScanFinding


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**container_count** | **int** | containerCount is how many containers in the workload run the image; the image&#39;s &#x60;counts&#x60; are not multiplied by it. | [optional] 
**counts** | [**ScanFindingsSeverityCounts**](ScanFindingsSeverityCounts.md) | counts are the vulnerabilities in the image by severity, each vulnerability, package and installed version counted once. | [optional] 
**fixable** | **int** | fixable is how many of the vulnerabilities in &#x60;counts&#x60; have a fixed version available. | [optional] 
**image** | **str** | image is the image reference, with its tag or digest. | [optional] 

## Example

```python
from astropulse._generated.models.image_scan_finding import ImageScanFinding

# TODO update the JSON string below
json = "{}"
# create an instance of ImageScanFinding from a JSON string
image_scan_finding_instance = ImageScanFinding.from_json(json)
# print the JSON string representation of the object
print(ImageScanFinding.to_json())

# convert the object into a dict
image_scan_finding_dict = image_scan_finding_instance.to_dict()
# create an instance of ImageScanFinding from a dict
image_scan_finding_from_dict = ImageScanFinding.from_dict(image_scan_finding_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


