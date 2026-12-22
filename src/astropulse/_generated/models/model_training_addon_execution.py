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
from typing_extensions import Annotated
from astropulse._generated.models.model_training_step_resources import ModelTrainingStepResources
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelTrainingAddonExecution(BaseModel):
    """
    ModelTrainingAddonExecution
    """ # noqa: E501
    step_resources: Optional[ModelTrainingStepResources] = Field(default=None, description="stepResources is the CPU and memory each step before or after the nodes gets. Left out, every setting's default.", alias="stepResources")
    step_retries: Optional[Annotated[int, Field(le=10, strict=True, ge=0)]] = Field(default=2, description="stepRetries is how many times a failed step before the nodes, such as a download or the code checkout, is tried again before the run fails, from 0 to 10. Left out, 2.", alias="stepRetries")
    step_timeout: Optional[StrictStr] = Field(default='6h', description="stepTimeout is how long one try of a step before or after the nodes, such as a download, the code checkout or the publish of the model, may run before it is stopped and, within `stepRetries`, tried again, such as 6h, from 10m to 24h. Left out, 6h: room to download or publish a model of several hundred GiB from a slow source, while a step that hangs gives back the run's GPU nodes within hours instead of at the run's own deadline.", alias="stepTimeout")
    termination_grace_period: Optional[StrictStr] = Field(default='2m', description="terminationGracePeriod is how long a run's node has to save a checkpoint once it is told to stop, by a preemption, a reclaimed node or a restart, before it is killed, such as 2m, from 1s to 1h. Left out, 2m.", alias="terminationGracePeriod")
    __properties: ClassVar[List[str]] = ["stepResources", "stepRetries", "stepTimeout", "terminationGracePeriod"]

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
        """Create an instance of ModelTrainingAddonExecution from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of step_resources
        if self.step_resources:
            _dict['stepResources'] = self.step_resources.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ModelTrainingAddonExecution from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "stepResources": ModelTrainingStepResources.from_dict(obj["stepResources"]) if obj.get("stepResources") is not None else None,
            "stepRetries": obj.get("stepRetries") if obj.get("stepRetries") is not None else 2,
            "stepTimeout": obj.get("stepTimeout") if obj.get("stepTimeout") is not None else '6h',
            "terminationGracePeriod": obj.get("terminationGracePeriod") if obj.get("terminationGracePeriod") is not None else '2m'
        })
        return _obj


