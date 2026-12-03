# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.addon_workload_identity import AddonWorkloadIdentity
from astropulse._generated.models.model_training_addon_execution import ModelTrainingAddonExecution
from astropulse._generated.models.model_training_addon_inputs import ModelTrainingAddonInputs
from astropulse._generated.models.model_training_addon_output import ModelTrainingAddonOutput
from astropulse._generated.models.model_training_addon_workspace import ModelTrainingAddonWorkspace
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelTrainingAddonConfiguration(BaseModel):
    """
    ModelTrainingAddonConfiguration
    """ # noqa: E501
    execution: Optional[ModelTrainingAddonExecution] = Field(default=None, description="execution is how training runs retry their steps and stop their nodes. A run restarts after its code fails on a node up to 3 times, a fixed policy. Left out, every setting's default.")
    identity: Optional[AddonWorkloadIdentity] = Field(default=None, description="identity is the cloud identity a run's bucket steps run as: the step that publishes its model, to write to `output`'s bucket, and the step that reads a bucket input of the identity's cloud that Trainer's initializers cannot read. The training itself never runs as it.")
    inputs: Optional[ModelTrainingAddonInputs] = Field(default=None, description="inputs is how training runs read their base model and dataset.")
    output: Optional[ModelTrainingAddonOutput] = Field(default=None, description="output is where a run's model goes once the run succeeds. Left out, it stays on the run's workspace.")
    workspace: Optional[ModelTrainingAddonWorkspace] = Field(default=None, description="workspace is where training runs keep their files. Required before a training application can run on the cluster.")
    __properties: ClassVar[List[str]] = ["execution", "identity", "inputs", "output", "workspace"]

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
        """Create an instance of ModelTrainingAddonConfiguration from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of execution
        if self.execution:
            _dict['execution'] = self.execution.to_dict()
        # override the default output from pydantic by calling `to_dict()` of identity
        if self.identity:
            _dict['identity'] = self.identity.to_dict()
        # override the default output from pydantic by calling `to_dict()` of inputs
        if self.inputs:
            _dict['inputs'] = self.inputs.to_dict()
        # override the default output from pydantic by calling `to_dict()` of output
        if self.output:
            _dict['output'] = self.output.to_dict()
        # override the default output from pydantic by calling `to_dict()` of workspace
        if self.workspace:
            _dict['workspace'] = self.workspace.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ModelTrainingAddonConfiguration from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "execution": ModelTrainingAddonExecution.from_dict(obj["execution"]) if obj.get("execution") is not None else None,
            "identity": AddonWorkloadIdentity.from_dict(obj["identity"]) if obj.get("identity") is not None else None,
            "inputs": ModelTrainingAddonInputs.from_dict(obj["inputs"]) if obj.get("inputs") is not None else None,
            "output": ModelTrainingAddonOutput.from_dict(obj["output"]) if obj.get("output") is not None else None,
            "workspace": ModelTrainingAddonWorkspace.from_dict(obj["workspace"]) if obj.get("workspace") is not None else None
        })
        return _obj


