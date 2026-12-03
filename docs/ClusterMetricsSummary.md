# ClusterMetricsSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**application_count** | **int** | applicationCount is every platform-managed application deployed to the cluster, regardless of whether it reported in this window. | [optional] 
**cluster_id** | **str** | clusterId identifies the cluster. | [optional] 
**cluster_name** | **str** | clusterName is its name. | [optional] 
**complete** | **bool** | complete is false when any sample in the window missed some of the application&#39;s instances; true when none did, including when there were no samples. | [optional] 
**empty_message** | **str** | emptyMessage says why no application reported usage in the window and what to do next. Set only when none did. | [optional] 
**last_received_at** | **str** | lastReceivedAt is the most recent sample window-end across every reporting application, absent when nothing reported. | [optional] 
**reporting_application_count** | **int** | reportingApplicationCount is how many of those applications had at least one sample in the window. | [optional] 
**sample_count** | **int** | sampleCount is the total stored samples every reporting application contributed in the window. | [optional] 
**totals** | [**MetricsDimensions**](MetricsDimensions.md) | totals is what every reporting application added up to. | [optional] 
**window** | [**CostWindow**](CostWindow.md) | window is the time range this summary covers. | [optional] 

## Example

```python
from astropulse._generated.models.cluster_metrics_summary import ClusterMetricsSummary

# TODO update the JSON string below
json = "{}"
# create an instance of ClusterMetricsSummary from a JSON string
cluster_metrics_summary_instance = ClusterMetricsSummary.from_json(json)
# print the JSON string representation of the object
print(ClusterMetricsSummary.to_json())

# convert the object into a dict
cluster_metrics_summary_dict = cluster_metrics_summary_instance.to_dict()
# create an instance of ClusterMetricsSummary from a dict
cluster_metrics_summary_from_dict = ClusterMetricsSummary.from_dict(cluster_metrics_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


