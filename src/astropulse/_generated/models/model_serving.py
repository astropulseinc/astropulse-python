# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from typing_extensions import Annotated
from astropulse._generated.models.model_api_format import ModelAPIFormat
from astropulse._generated.models.model_multimodal import ModelMultimodal
from astropulse._generated.models.model_weight_loading import ModelWeightLoading
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelServing(BaseModel):
    """
    ModelServing
    """ # noqa: E501
    api_format: Optional[ModelAPIFormat] = Field(default=None, description="The API the endpoint speaks. Omitted, a generative runtime serves its OpenAI-compatible API and any other runtime its own prediction API.", alias="apiFormat")
    cpu_threads: Optional[Annotated[int, Field(le=1024, strict=True, ge=1)]] = Field(default=None, description="The inference threads of a replica on CPU on AstroPulse's generative runtime (OMP_NUM_THREADS). Defaults to the replica's whole CPU cores less the one vLLM keeps for its server, at least one.", alias="cpuThreads")
    kv_cache_size: Optional[StrictStr] = Field(default=None, description="The memory the generative runtime reserves for its KV cache, as a Kubernetes quantity (\"2Gi\"): out of resources.memory on CPU, device memory per GPU on a GPU. Left unset, the runtime works it out from resources.memory on CPU and from the device on a GPU; an embedding model ignores it.", alias="kvCacheSize")
    max_adapter_rank: Optional[StrictInt] = Field(default=None, description="maxAdapterRank is the highest LoRA rank the adapters are served with. Omitted, it is 16, the runtime's own default. Set it when an adapter's rank is above 16, or when the dry run cannot read an adapter's rank (pvc://), to one of 1, 8, 16, 32, 64, 128, 256, 320 or 512 at least the highest rank.", alias="maxAdapterRank")
    max_concurrent_requests: Optional[Annotated[int, Field(le=1024, strict=True, ge=1)]] = Field(default=None, description="The most requests one replica serves at once; further requests wait, where scaling.metric.requestsWaiting counts them. Defaults to two per CPU core on CPU and to the runtime's own limit on a GPU.", alias="maxConcurrentRequests")
    max_context_tokens: Optional[Annotated[int, Field(strict=True, ge=1)]] = Field(default=None, description="Caps the context window the runtime allocates for. Left unset on CPU, the generative runtime takes the longest context its KV cache holds, up to the model's own.", alias="maxContextTokens")
    multimodal: Optional[ModelMultimodal] = Field(default=None, description="Caps how many media items one request may carry, for a vision, video or audio model. Such a model is one model, not a pipeline: the generative runtime loads the encoder in the same process and accepts image, video and audio parts on the same chat-completions endpoint the text-only model answers on.  These are per-request limits the runtime allocates for, not quotas applied after the fact. The engine reserves memory against them when it starts, so raising a limit costs memory on every replica whether or not a caller ever sends that many items, and a request carrying more than the limit is refused rather than queued. Leaving a modality unset keeps the runtime's own limit for it.  Generative runtimes only, and refused behind a serving runtime AstroPulse did not install: the limit resolves into that runtime's own flag, and AstroPulse renders flags only for the runtimes it installs.")
    weight_loading: Optional[ModelWeightLoading] = Field(default=None, description="How a replica loads the model's weights. Download, the default, copies the folder in `uri` to the replica's node before the runtime starts; Stream reads the safetensors files from an s3://, gs:// or Azure Blob folder straight into GPU memory, as the model-serving add-on's identity.", alias="weightLoading")
    __properties: ClassVar[List[str]] = ["apiFormat", "cpuThreads", "kvCacheSize", "maxAdapterRank", "maxConcurrentRequests", "maxContextTokens", "multimodal", "weightLoading"]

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
        """Create an instance of ModelServing from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of multimodal
        if self.multimodal:
            _dict['multimodal'] = self.multimodal.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ModelServing from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "apiFormat": obj.get("apiFormat"),
            "cpuThreads": obj.get("cpuThreads"),
            "kvCacheSize": obj.get("kvCacheSize"),
            "maxAdapterRank": obj.get("maxAdapterRank"),
            "maxConcurrentRequests": obj.get("maxConcurrentRequests"),
            "maxContextTokens": obj.get("maxContextTokens"),
            "multimodal": ModelMultimodal.from_dict(obj["multimodal"]) if obj.get("multimodal") is not None else None,
            "weightLoading": obj.get("weightLoading")
        })
        return _obj


