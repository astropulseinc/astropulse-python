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
from astropulse._generated.models.training_m_lflow import TrainingMLflow
from astropulse._generated.models.training_tracker_type import TrainingTrackerType
from astropulse._generated.models.training_wand_b import TrainingWandB
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingTracking(BaseModel):
    """
    TrainingTracking
    """ # noqa: E501
    mlflow: Optional[TrainingMLflow] = Field(default=None, description="mlflow is where the run reports in MLflow, set when `type` is `MLflow`.")
    type: Optional[TrainingTrackerType] = Field(default=None, description="type is the tracker, one the organization has connected as an integration: `WandB` (Weights & Biases) or `MLflow`.")
    wandb: Optional[TrainingWandB] = Field(default=None, description="wandb is where the run reports in Weights & Biases, set when `type` is `WandB`.")
    __properties: ClassVar[List[str]] = ["mlflow", "type", "wandb"]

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
        """Create an instance of TrainingTracking from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of mlflow
        if self.mlflow:
            _dict['mlflow'] = self.mlflow.to_dict()
        # override the default output from pydantic by calling `to_dict()` of wandb
        if self.wandb:
            _dict['wandb'] = self.wandb.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TrainingTracking from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "mlflow": TrainingMLflow.from_dict(obj["mlflow"]) if obj.get("mlflow") is not None else None,
            "type": obj.get("type"),
            "wandb": TrainingWandB.from_dict(obj["wandb"]) if obj.get("wandb") is not None else None
        })
        return _obj


