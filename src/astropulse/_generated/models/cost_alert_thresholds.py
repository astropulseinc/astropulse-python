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
from typing import Any, ClassVar, Dict, List, Optional, Union
from typing_extensions import Annotated
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class CostAlertThresholds(BaseModel):
    """
    CostAlertThresholds
    """ # noqa: E501
    absolute_floor_per_day: Optional[Union[Annotated[float, Field(strict=True, ge=0)], Annotated[int, Field(strict=True, ge=0)]]] = Field(default=None, description="absoluteFloorPerDay is the amount by which that day's cost must also exceed the daily average, in the currency of the cluster's cost. Omitted or 0 uses the platform's value.", alias="absoluteFloorPerDay")
    min_baseline_days: Optional[Annotated[int, Field(le=7, strict=True, ge=0)]] = Field(default=None, description="minBaselineDays is the number of complete days of cost, up to 7, a cluster needs in the week before it is judged. Omitted or 0 uses the platform's value.", alias="minBaselineDays")
    percent_increase_threshold: Optional[Union[Annotated[float, Field(strict=True, ge=0)], Annotated[int, Field(strict=True, ge=0)]]] = Field(default=None, description="percentIncreaseThreshold is the percent by which a cluster's cost over the last day must exceed its daily average over the week before. Omitted or 0 uses the platform's value.", alias="percentIncreaseThreshold")
    __properties: ClassVar[List[str]] = ["absoluteFloorPerDay", "minBaselineDays", "percentIncreaseThreshold"]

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
        """Create an instance of CostAlertThresholds from a JSON string"""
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
        """Create an instance of CostAlertThresholds from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "absoluteFloorPerDay": obj.get("absoluteFloorPerDay"),
            "minBaselineDays": obj.get("minBaselineDays"),
            "percentIncreaseThreshold": obj.get("percentIncreaseThreshold")
        })
        return _obj


