# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.run_artifact import RunArtifact
from astropulse._generated.models.run_checkpoints import RunCheckpoints
from astropulse._generated.models.run_condition import RunCondition
from astropulse._generated.models.run_input_download import RunInputDownload
from astropulse._generated.models.run_progress import RunProgress
from astropulse._generated.models.run_restart import RunRestart
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ApplicationRunStatus(BaseModel):
    """
    ApplicationRunStatus
    """ # noqa: E501
    accelerator: Optional[StrictStr] = Field(default=None, description="accelerator is the accelerators the run holds, in words, such as `8 H100 per node` or `2 nodes, 8 H100 per node`; absent for a run without one.")
    active_seconds: Optional[StrictInt] = Field(default=None, description="activeSeconds is the run's running time across every admission, its setup and publishing included.", alias="activeSeconds")
    admitted_at: Optional[datetime] = Field(default=None, description="admittedAt is when the run was first admitted to its resources; absent until it is. Each restart's own start is in `restarts`.", alias="admittedAt")
    artifact: Optional[RunArtifact] = Field(default=None, description="artifact is where the run saved what it produced, for a Training run its trained model; absent until the run succeeds.")
    cancel_eligible: Optional[StrictBool] = Field(default=None, description="cancelEligible is whether the run can be canceled now.", alias="cancelEligible")
    cancel_unavailable_reason: Optional[StrictStr] = Field(default=None, description="cancelUnavailableReason says why the run cannot be canceled; set whenever cancelEligible is false.", alias="cancelUnavailableReason")
    checkpoints: Optional[RunCheckpoints] = Field(default=None, description="checkpoints are what the run's checkpoints folder held when one of its nodes last stopped: while the run is pending, a listing taken since its latest attempt started; once it settled, the one its version kept. Absent when there is none, so what the folder holds is not known.")
    completed_at: Optional[datetime] = Field(default=None, description="completedAt is when the run finished or failed; absent until it does.", alias="completedAt")
    conditions: Optional[List[RunCondition]] = Field(default=None, description="conditions are the run's `Admitted`, `Running`, `Succeeded` and `Failed` conditions, each `Unknown` until the cluster reports the run. A version that was canceled, stopped or ended with no report shows its own end, whatever the cluster last reported.")
    counted_restart_count: Optional[StrictInt] = Field(default=None, description="countedRestartCount is how many of `restartCount` counted toward `maxRestarts`, as the run's JobSet counts them (`restartsCountTowardsMax`): restarts after a failure, such as the code exiting with an error or running out of memory. A restart after the cluster took a node pod away (a drain, an eviction, a preemption, a deleted node) counts none when that pod's failure ended the attempt, and a requeue is no restart of the JobSet. Absent until the cluster reports the run.", alias="countedRestartCount")
    duration_seconds: Optional[StrictInt] = Field(default=None, description="durationSeconds is how long the run's code ran, summed across its restarts: the time `maxDurationSeconds` bounds. Setup before the code starts and publishing after it ends do not count. Absent until the cluster reports the run.", alias="durationSeconds")
    inputs: Optional[List[RunInputDownload]] = Field(default=None, description="inputs are the base model and dataset the run downloads, each with what it downloads of it; absent for a run that names neither.")
    max_duration_seconds: Optional[StrictInt] = Field(default=None, description="maxDurationSeconds is how long the run's code may run, summed across its restarts, as applied, the default included; absent when the version kept no spec.", alias="maxDurationSeconds")
    max_restarts: Optional[StrictInt] = Field(default=None, description="maxRestarts is how many counted restarts this run may take; one more stops it and it fails. It is the version's `source.training.maxRestarts`, the default included; absent when the version kept no spec.", alias="maxRestarts")
    progress: Optional[RunProgress] = Field(default=None, description="progress is what the run's code reported about itself; absent until it first reports.")
    rerun_eligible: Optional[StrictBool] = Field(default=None, description="rerunEligible is whether the run can be started again now.", alias="rerunEligible")
    rerun_unavailable_reason: Optional[StrictStr] = Field(default=None, description="rerunUnavailableReason says why the run cannot be started again; set whenever rerunEligible is false.", alias="rerunUnavailableReason")
    restart_count: Optional[StrictInt] = Field(default=None, description="restartCount is how many times the run started again, for any cause: after its code failed, the cluster took a node away, or it was preempted or requeued. It counts every restart, including those `restarts` lists as one.", alias="restartCount")
    restarts: Optional[List[RunRestart]] = Field(default=None, description="restarts are the times the platform saw the run start again, oldest first, at most 32, each with how far the run had come before it and where it continued from; absent when it saw none. Restarts close together can be one entry, so the list can be shorter than `restartCount`.")
    serve_eligible: Optional[StrictBool] = Field(default=None, description="serveEligible is whether a Model source can serve the run's artifact now.", alias="serveEligible")
    serve_unavailable_reason: Optional[StrictStr] = Field(default=None, description="serveUnavailableReason says why a Model source cannot serve the run's artifact; set whenever serveEligible is false.", alias="serveUnavailableReason")
    version: Optional[StrictStr] = Field(default=None, description="version is the application version the run is, such as `v3`.")
    __properties: ClassVar[List[str]] = ["accelerator", "activeSeconds", "admittedAt", "artifact", "cancelEligible", "cancelUnavailableReason", "checkpoints", "completedAt", "conditions", "countedRestartCount", "durationSeconds", "inputs", "maxDurationSeconds", "maxRestarts", "progress", "rerunEligible", "rerunUnavailableReason", "restartCount", "restarts", "serveEligible", "serveUnavailableReason", "version"]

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
        """Create an instance of ApplicationRunStatus from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in conditions (list)
        _items = []
        if self.conditions:
            for _item_conditions in self.conditions:
                if _item_conditions:
                    _items.append(_item_conditions.to_dict())
            _dict['conditions'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in inputs (list)
        _items = []
        if self.inputs:
            for _item_inputs in self.inputs:
                if _item_inputs:
                    _items.append(_item_inputs.to_dict())
            _dict['inputs'] = _items
        # override the default output from pydantic by calling `to_dict()` of progress
        if self.progress:
            _dict['progress'] = self.progress.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in restarts (list)
        _items = []
        if self.restarts:
            for _item_restarts in self.restarts:
                if _item_restarts:
                    _items.append(_item_restarts.to_dict())
            _dict['restarts'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ApplicationRunStatus from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "accelerator": obj.get("accelerator"),
            "activeSeconds": obj.get("activeSeconds"),
            "admittedAt": obj.get("admittedAt"),
            "artifact": RunArtifact.from_dict(obj["artifact"]) if obj.get("artifact") is not None else None,
            "cancelEligible": obj.get("cancelEligible"),
            "cancelUnavailableReason": obj.get("cancelUnavailableReason"),
            "checkpoints": RunCheckpoints.from_dict(obj["checkpoints"]) if obj.get("checkpoints") is not None else None,
            "completedAt": obj.get("completedAt"),
            "conditions": [RunCondition.from_dict(_item) for _item in obj["conditions"]] if obj.get("conditions") is not None else None,
            "countedRestartCount": obj.get("countedRestartCount"),
            "durationSeconds": obj.get("durationSeconds"),
            "inputs": [RunInputDownload.from_dict(_item) for _item in obj["inputs"]] if obj.get("inputs") is not None else None,
            "maxDurationSeconds": obj.get("maxDurationSeconds"),
            "maxRestarts": obj.get("maxRestarts"),
            "progress": RunProgress.from_dict(obj["progress"]) if obj.get("progress") is not None else None,
            "rerunEligible": obj.get("rerunEligible"),
            "rerunUnavailableReason": obj.get("rerunUnavailableReason"),
            "restartCount": obj.get("restartCount"),
            "restarts": [RunRestart.from_dict(_item) for _item in obj["restarts"]] if obj.get("restarts") is not None else None,
            "serveEligible": obj.get("serveEligible"),
            "serveUnavailableReason": obj.get("serveUnavailableReason"),
            "version": obj.get("version")
        })
        return _obj


