# InferenceMetricsSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**generation_tokens_per_second** | **float** | generationTokensPerSecond is how many output tokens were produced each second. Generative runtimes only. | [optional] 
**kv_cache_utilization** | **float** | kvCacheUtilization is the fraction (0..1) of the accelerator&#39;s KV cache in use. Generative runtimes only. | [optional] 
**measured_seconds** | **float** | measuredSeconds is how much of the requested range actually had stored windows behind it, so a figure resting on ten minutes of a day is not mistaken for the day. | [optional] 
**prompt_tokens_per_second** | **float** | promptTokensPerSecond is how many input tokens were consumed each second. Generative runtimes only. | [optional] 
**request_count** | **float** | requestCount is how many observations the percentiles above rest on. | [optional] 
**request_latency_mean_seconds** | **float** | requestLatencyMeanSeconds is the mean end-to-end request latency. | [optional] 
**request_latency_p50_seconds** | **float** | requestLatencyP50Seconds is the median end-to-end request latency. | [optional] 
**request_latency_p95_seconds** | **float** | requestLatencyP95Seconds is the 95th-percentile end-to-end request latency. | [optional] 
**request_latency_p99_seconds** | **float** | requestLatencyP99Seconds is the 99th-percentile end-to-end request latency. | [optional] 
**requests_per_second** | **float** | requestsPerSecond is how many requests the model served each second. | [optional] 
**requests_running** | **float** | requestsRunning is the mean number of requests executing at once across the range, idle windows included. | [optional] 
**requests_running_latest** | **float** | requestsRunningLatest is the number of requests executing at once in the latest window. | [optional] 
**requests_waiting** | **float** | requestsWaiting is the mean number of requests queued for execution; queue-depth autoscaling follows it. | [optional] 
**requests_waiting_latest** | **float** | requestsWaitingLatest is the number of requests queued for execution in the latest window. | [optional] 
**runtime** | [**InferenceRuntime**](InferenceRuntime.md) | runtime is the serving runtime family the numbers came from, which says which of the fields below to expect. | [optional] 
**runtime_name** | **str** | runtimeName is the serving runtime by name, such as sklearnserver or vLLM. Absent when the image names nothing recognisable. | [optional] 
**time_per_output_token_p50_seconds** | **float** | timePerOutputTokenP50Seconds is the median gap between output tokens once the stream has started. Generative runtimes only. | [optional] 
**time_per_output_token_p95_seconds** | **float** | timePerOutputTokenP95Seconds is the 95th-percentile gap between output tokens. Generative runtimes only. | [optional] 
**time_to_first_token_p50_seconds** | **float** | timeToFirstTokenP50Seconds is the median wait for the first token. Generative runtimes only. | [optional] 
**time_to_first_token_p95_seconds** | **float** | timeToFirstTokenP95Seconds is the 95th-percentile wait for the first token. Generative runtimes only. | [optional] 
**time_to_first_token_p99_seconds** | **float** | timeToFirstTokenP99Seconds is the 99th-percentile wait for the first token. Generative runtimes only. | [optional] 

## Example

```python
from astropulse._generated.models.inference_metrics_summary import InferenceMetricsSummary

# TODO update the JSON string below
json = "{}"
# create an instance of InferenceMetricsSummary from a JSON string
inference_metrics_summary_instance = InferenceMetricsSummary.from_json(json)
# print the JSON string representation of the object
print(InferenceMetricsSummary.to_json())

# convert the object into a dict
inference_metrics_summary_dict = inference_metrics_summary_instance.to_dict()
# create an instance of InferenceMetricsSummary from a dict
inference_metrics_summary_from_dict = InferenceMetricsSummary.from_dict(inference_metrics_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


