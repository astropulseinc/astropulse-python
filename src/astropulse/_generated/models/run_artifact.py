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
from astropulse._generated.models.run_artifact_type import RunArtifactType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class RunArtifact(BaseModel):
    """
    RunArtifact
    """ # noqa: E501
    adapter_rank: Optional[StrictInt] = Field(default=None, description="adapterRank is an adapter's LoRA rank r, as the adapter records it, which a Model source serving it needs serving.maxAdapterRank to hold; absent for a model, or when it could not be read.", alias="adapterRank")
    size_bytes: Optional[StrictInt] = Field(default=None, description="sizeBytes is how much disk a model the run saved takes, in bytes, as its publish step measured it; absent for an adapter, or when the run did not report it.", alias="sizeBytes")
    type: Optional[RunArtifactType] = Field(default=None, description="type is what the artifact holds: a model a Model source serves, or an adapter, which loads only on its base model; absent when the run's cluster could not read which it is.")
    uri: Optional[StrictStr] = Field(default=None, description="uri is where the artifact was saved, as a URI a Model source's `uri` accepts: on the run's workspace, such as `pvc://ranker-7f3a9c-workspace/runs/v3/output`, served only in the same namespace on the same cluster; or published to a bucket folder, such as `s3://models/runs/ranker-lzx3k9a1q2/v3/`, served from any cluster.")
    __properties: ClassVar[List[str]] = ["adapterRank", "sizeBytes", "type", "uri"]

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
        """Create an instance of RunArtifact from a JSON string"""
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
        """Create an instance of RunArtifact from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "adapterRank": obj.get("adapterRank"),
            "sizeBytes": obj.get("sizeBytes"),
            "type": obj.get("type"),
            "uri": obj.get("uri")
        })
        return _obj


