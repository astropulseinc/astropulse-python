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
from pydantic import BaseModel, ConfigDict, Field, StrictInt
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.run_metric import RunMetric
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class RunProgress(BaseModel):
    """
    RunProgress
    """ # noqa: E501
    estimated_remaining_seconds: Optional[StrictInt] = Field(default=None, description="estimatedRemainingSeconds is how long the code expects the run still to take; absent when it does not say.", alias="estimatedRemainingSeconds")
    first_updated_at: Optional[datetime] = Field(default=None, description="firstUpdatedAt is when the run first reported progress; minus `admittedAt`, it is how long the run took to start. Absent until the run reports progress.", alias="firstUpdatedAt")
    metrics: Optional[List[RunMetric]] = Field(default=None, description="metrics are the latest values the code reports, by the names it gives them, such as `loss`; at most 16.")
    percent: Optional[StrictInt] = Field(default=None, description="percent is how much of the run is done, from 0 to 100; absent when the code does not say.")
    step: Optional[StrictInt] = Field(default=None, description="step is the training step the run is at, of `totalSteps`; after a restart the last one before it, until the run trains again. Absent when the code reports none or more than `totalSteps`, and once it reports 100 percent.")
    updated_at: Optional[datetime] = Field(default=None, description="updatedAt is when the code last reported; absent when the latest report of the run carries no progress.", alias="updatedAt")
    __properties: ClassVar[List[str]] = ["estimatedRemainingSeconds", "firstUpdatedAt", "metrics", "percent", "step", "updatedAt"]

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
        """Create an instance of RunProgress from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in metrics (list)
        _items = []
        if self.metrics:
            for _item_metrics in self.metrics:
                if _item_metrics:
                    _items.append(_item_metrics.to_dict())
            _dict['metrics'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of RunProgress from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "estimatedRemainingSeconds": obj.get("estimatedRemainingSeconds"),
            "firstUpdatedAt": obj.get("firstUpdatedAt"),
            "metrics": [RunMetric.from_dict(_item) for _item in obj["metrics"]] if obj.get("metrics") is not None else None,
            "percent": obj.get("percent"),
            "step": obj.get("step"),
            "updatedAt": obj.get("updatedAt")
        })
        return _obj


