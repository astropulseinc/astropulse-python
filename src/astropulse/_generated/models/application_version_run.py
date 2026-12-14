# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.run_artifact import RunArtifact
from astropulse._generated.models.run_checkpoints import RunCheckpoints
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ApplicationVersionRun(BaseModel):
    """
    ApplicationVersionRun
    """ # noqa: E501
    artifact: Optional[RunArtifact] = Field(default=None, description="artifact is where the run saved what it produced, for a Training run its trained model or adapter; absent when it has none to serve, and `serveUnavailableReason` says why.")
    checkpoints: Optional[RunCheckpoints] = Field(default=None, description="checkpoints are what the run's checkpoints folder held when one of its nodes last stopped before the version settled; absent when its cluster reported no listing taken since the run's latest attempt started (as for a run canceled, or stopped for its running time, while it ran), so what the folder held is not known, and once the run's folder is no longer kept.")
    serve_eligible: Optional[StrictBool] = Field(default=None, description="serveEligible is whether a Model source can serve the run's artifact now.", alias="serveEligible")
    serve_unavailable_reason: Optional[StrictStr] = Field(default=None, description="serveUnavailableReason says why a Model source cannot serve the run's artifact; set whenever serveEligible is false.", alias="serveUnavailableReason")
    __properties: ClassVar[List[str]] = ["artifact", "checkpoints", "serveEligible", "serveUnavailableReason"]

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
        """Create an instance of ApplicationVersionRun from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of artifact
        if self.artifact:
            _dict['artifact'] = self.artifact.to_dict()
        # override the default output from pydantic by calling `to_dict()` of checkpoints
        if self.checkpoints:
            _dict['checkpoints'] = self.checkpoints.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ApplicationVersionRun from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "artifact": RunArtifact.from_dict(obj["artifact"]) if obj.get("artifact") is not None else None,
            "checkpoints": RunCheckpoints.from_dict(obj["checkpoints"]) if obj.get("checkpoints") is not None else None,
            "serveEligible": obj.get("serveEligible"),
            "serveUnavailableReason": obj.get("serveUnavailableReason")
        })
        return _obj


