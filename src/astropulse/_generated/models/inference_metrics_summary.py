# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional, Union
from astropulse._generated.models.inference_runtime import InferenceRuntime
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class InferenceMetricsSummary(BaseModel):
    """
    InferenceMetricsSummary
    """ # noqa: E501
    generation_tokens_per_second: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="generationTokensPerSecond is how many output tokens were produced each second. Generative runtimes only.", alias="generationTokensPerSecond")
    kv_cache_utilization: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="kvCacheUtilization is the fraction (0..1) of the accelerator's KV cache in use. Generative runtimes only.", alias="kvCacheUtilization")
    measured_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="measuredSeconds is how much of the requested range actually had stored windows behind it, so a figure resting on ten minutes of a day is not mistaken for the day.", alias="measuredSeconds")
    prompt_tokens_per_second: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="promptTokensPerSecond is how many input tokens were consumed each second. Generative runtimes only.", alias="promptTokensPerSecond")
    request_count: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestCount is how many observations the percentiles above rest on.", alias="requestCount")
    request_latency_mean_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestLatencyMeanSeconds is the mean end-to-end request latency.", alias="requestLatencyMeanSeconds")
    request_latency_p50_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestLatencyP50Seconds is the median end-to-end request latency.", alias="requestLatencyP50Seconds")
    request_latency_p95_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestLatencyP95Seconds is the 95th-percentile end-to-end request latency.", alias="requestLatencyP95Seconds")
    request_latency_p99_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestLatencyP99Seconds is the 99th-percentile end-to-end request latency.", alias="requestLatencyP99Seconds")
    requests_per_second: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestsPerSecond is how many requests the model served each second.", alias="requestsPerSecond")
    requests_running: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestsRunning is the mean number of requests executing at once across the range, idle windows included.", alias="requestsRunning")
    requests_running_latest: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestsRunningLatest is the number of requests executing at once in the latest window.", alias="requestsRunningLatest")
    requests_waiting: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestsWaiting is the mean number of requests queued for execution; queue-depth autoscaling follows it.", alias="requestsWaiting")
    requests_waiting_latest: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="requestsWaitingLatest is the number of requests queued for execution in the latest window.", alias="requestsWaitingLatest")
    runtime: Optional[InferenceRuntime] = Field(default=None, description="runtime is the serving runtime family the numbers came from, which says which of the fields below to expect.")
    runtime_name: Optional[StrictStr] = Field(default=None, description="runtimeName is the serving runtime by name, such as sklearnserver or vLLM. Absent when the image names nothing recognisable.", alias="runtimeName")
    time_per_output_token_p50_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="timePerOutputTokenP50Seconds is the median gap between output tokens once the stream has started. Generative runtimes only.", alias="timePerOutputTokenP50Seconds")
    time_per_output_token_p95_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="timePerOutputTokenP95Seconds is the 95th-percentile gap between output tokens. Generative runtimes only.", alias="timePerOutputTokenP95Seconds")
    time_to_first_token_p50_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="timeToFirstTokenP50Seconds is the median wait for the first token. Generative runtimes only.", alias="timeToFirstTokenP50Seconds")
    time_to_first_token_p95_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="timeToFirstTokenP95Seconds is the 95th-percentile wait for the first token. Generative runtimes only.", alias="timeToFirstTokenP95Seconds")
    time_to_first_token_p99_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="timeToFirstTokenP99Seconds is the 99th-percentile wait for the first token. Generative runtimes only.", alias="timeToFirstTokenP99Seconds")
    __properties: ClassVar[List[str]] = ["generationTokensPerSecond", "kvCacheUtilization", "measuredSeconds", "promptTokensPerSecond", "requestCount", "requestLatencyMeanSeconds", "requestLatencyP50Seconds", "requestLatencyP95Seconds", "requestLatencyP99Seconds", "requestsPerSecond", "requestsRunning", "requestsRunningLatest", "requestsWaiting", "requestsWaitingLatest", "runtime", "runtimeName", "timePerOutputTokenP50Seconds", "timePerOutputTokenP95Seconds", "timeToFirstTokenP50Seconds", "timeToFirstTokenP95Seconds", "timeToFirstTokenP99Seconds"]

    model_config = ConfigDict(
        validate_by_name=True,
        validate_by_alias=True,
        validate_assignment=True,
        protected_namespaces=(),
    )


    def to_str(self) -> str:
        """Returns the string representation of the model using alias"""
        return pprint.pformat(self.model_dump(by_alias=True))

    def to_json(self) -> str:
        """Returns the JSON representation of the model using alias"""
        return json.dumps(to_jsonable_python(self.to_dict()))

    @classmethod
    def from_json(cls, json_str: str) -> Optional[Self]:
        """Create an instance of InferenceMetricsSummary from a JSON string"""
        return cls.from_dict(json.loads(json_str))

    def to_dict(self) -> Dict[str, Any]:
        """Return the dictionary representation of the model using alias.

        This has the following differences from calling pydantic's
        `self.model_dump(by_alias=True)`:

        * `None` is only added to the output dict for nullable fields that
          were set at model initialization. Other fields with value `None`
          are ignored.
        """
        excluded_fields: Set[str] = set([
        ])

        _dict = self.model_dump(
            by_alias=True,
            exclude=excluded_fields,
            exclude_none=True,
        )
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of InferenceMetricsSummary from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "generationTokensPerSecond": obj.get("generationTokensPerSecond"),
            "kvCacheUtilization": obj.get("kvCacheUtilization"),
            "measuredSeconds": obj.get("measuredSeconds"),
            "promptTokensPerSecond": obj.get("promptTokensPerSecond"),
            "requestCount": obj.get("requestCount"),
            "requestLatencyMeanSeconds": obj.get("requestLatencyMeanSeconds"),
            "requestLatencyP50Seconds": obj.get("requestLatencyP50Seconds"),
            "requestLatencyP95Seconds": obj.get("requestLatencyP95Seconds"),
            "requestLatencyP99Seconds": obj.get("requestLatencyP99Seconds"),
            "requestsPerSecond": obj.get("requestsPerSecond"),
            "requestsRunning": obj.get("requestsRunning"),
            "requestsRunningLatest": obj.get("requestsRunningLatest"),
            "requestsWaiting": obj.get("requestsWaiting"),
            "requestsWaitingLatest": obj.get("requestsWaitingLatest"),
            "runtime": obj.get("runtime"),
            "runtimeName": obj.get("runtimeName"),
            "timePerOutputTokenP50Seconds": obj.get("timePerOutputTokenP50Seconds"),
            "timePerOutputTokenP95Seconds": obj.get("timePerOutputTokenP95Seconds"),
            "timeToFirstTokenP50Seconds": obj.get("timeToFirstTokenP50Seconds"),
            "timeToFirstTokenP95Seconds": obj.get("timeToFirstTokenP95Seconds"),
            "timeToFirstTokenP99Seconds": obj.get("timeToFirstTokenP99Seconds")
        })
        return _obj


