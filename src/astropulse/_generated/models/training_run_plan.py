# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.training_resources import TrainingResources
from astropulse._generated.models.training_run_cost import TrainingRunCost
from astropulse._generated.models.training_workspace import TrainingWorkspace
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingRunPlan(BaseModel):
    """
    TrainingRunPlan
    """ # noqa: E501
    accelerator: Optional[StrictStr] = Field(default=None, description="accelerator names the accelerators the run would hold, in words, such as `8 H100 per node` or `2 nodes, 8 H100 per node`; absent for a run without one.")
    cost: Optional[TrainingRunCost] = Field(default=None, description="cost estimates what the run's nodes cost at the cloud's list price, for an hour and for the code's time limit, maxDuration.")
    max_duration: Optional[StrictStr] = Field(default=None, description="maxDuration is how long the run's code may run, summed across its restarts, before the run is stopped and fails, such as 24h; reading its inputs and publishing its model do not count.", alias="maxDuration")
    resources: Optional[TrainingResources] = Field(default=None, description="resources is how many nodes the run spans and the hardware each node gets: `cpu` and `memory` are the request's, else its recipe's, else a container run's default size; `accelerator` is absent for a run on CPU.")
    workspace: Optional[TrainingWorkspace] = Field(default=None, description="workspace is the volume the run keeps its inputs, checkpoints and output on.")
    __properties: ClassVar[List[str]] = ["accelerator", "cost", "maxDuration", "resources", "workspace"]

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
        """Create an instance of TrainingRunPlan from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of cost
        if self.cost:
            _dict['cost'] = self.cost.to_dict()
        # override the default output from pydantic by calling `to_dict()` of resources
        if self.resources:
            _dict['resources'] = self.resources.to_dict()
        # override the default output from pydantic by calling `to_dict()` of workspace
        if self.workspace:
            _dict['workspace'] = self.workspace.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TrainingRunPlan from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "accelerator": obj.get("accelerator"),
            "cost": TrainingRunCost.from_dict(obj["cost"]) if obj.get("cost") is not None else None,
            "maxDuration": obj.get("maxDuration"),
            "resources": TrainingResources.from_dict(obj["resources"]) if obj.get("resources") is not None else None,
            "workspace": TrainingWorkspace.from_dict(obj["workspace"]) if obj.get("workspace") is not None else None
        })
        return _obj


