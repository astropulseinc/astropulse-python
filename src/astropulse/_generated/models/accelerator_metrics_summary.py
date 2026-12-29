# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictFloat, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional, Union
from astropulse._generated.models.accelerator_vendor import AcceleratorVendor
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class AcceleratorMetricsSummary(BaseModel):
    """
    AcceleratorMetricsSummary
    """ # noqa: E501
    device_count: Optional[StrictInt] = Field(default=None, description="deviceCount is the most devices the application held in any window of the range, a whole number to show.", alias="deviceCount")
    devices: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="devices is the mean number of devices the application held over the range.")
    hardware_slowdown_fraction: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="hardwareSlowdownFraction is the mean fraction (0..1) of the range the hardware slowed a device for an external power brake.", alias="hardwareSlowdownFraction")
    measured_seconds: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="measuredSeconds is how much of the requested range had stored windows behind it.", alias="measuredSeconds")
    memory_total_bytes: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="memoryTotalBytes is the devices' total memory, summed across them.", alias="memoryTotalBytes")
    memory_used_bytes: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="memoryUsedBytes is the mean device memory held, summed across the devices.", alias="memoryUsedBytes")
    power_cap_fraction: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="powerCapFraction is the mean fraction (0..1) of the range a device was slowed to stay under its power limit.", alias="powerCapFraction")
    power_watts: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="powerWatts is the mean board power draw, summed across the devices.", alias="powerWatts")
    sm_occupancy: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="smOccupancy is the mean fraction (0..1) of resident warp slots in use over the range.", alias="smOccupancy")
    source: Optional[StrictStr] = Field(default=None, description="source is the exporter they were read from, as on AcceleratorMetrics.")
    temperature_celsius: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="temperatureCelsius is the mean device temperature, averaged across them.", alias="temperatureCelsius")
    thermal_fraction: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="thermalFraction is the mean fraction (0..1) of the range a device was slowed because it ran too hot.", alias="thermalFraction")
    throttle_cause: Optional[StrictStr] = Field(default=None, description="throttleCause says in a few words what slowed the devices: \"Power limit\", which is normal under sustained full load, \"Too hot\" or \"Hardware slowdown\". Empty when nothing did or the cause is unknown.", alias="throttleCause")
    throttled_fraction: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="throttledFraction is at least this fraction (0..1) of the range a device ran slower for a power cap, a thermal limit or a hardware power brake.", alias="throttledFraction")
    utilization: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="utilization is the mean fraction (0..1) of the range the devices were executing any kernel.")
    vendor: Optional[AcceleratorVendor] = Field(default=None, description="vendor is the maker of the accelerators these numbers came from; absent when the catalog does not define it.")
    xid_errors: Optional[Union[StrictFloat, StrictInt]] = Field(default=None, description="xidErrors is how many XID faults the devices reported across the range, in total.", alias="xidErrors")
    __properties: ClassVar[List[str]] = ["deviceCount", "devices", "hardwareSlowdownFraction", "measuredSeconds", "memoryTotalBytes", "memoryUsedBytes", "powerCapFraction", "powerWatts", "smOccupancy", "source", "temperatureCelsius", "thermalFraction", "throttleCause", "throttledFraction", "utilization", "vendor", "xidErrors"]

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
        """Create an instance of AcceleratorMetricsSummary from a JSON string"""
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
        """Create an instance of AcceleratorMetricsSummary from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "deviceCount": obj.get("deviceCount"),
            "devices": obj.get("devices"),
            "hardwareSlowdownFraction": obj.get("hardwareSlowdownFraction"),
            "measuredSeconds": obj.get("measuredSeconds"),
            "memoryTotalBytes": obj.get("memoryTotalBytes"),
            "memoryUsedBytes": obj.get("memoryUsedBytes"),
            "powerCapFraction": obj.get("powerCapFraction"),
            "powerWatts": obj.get("powerWatts"),
            "smOccupancy": obj.get("smOccupancy"),
            "source": obj.get("source"),
            "temperatureCelsius": obj.get("temperatureCelsius"),
            "thermalFraction": obj.get("thermalFraction"),
            "throttleCause": obj.get("throttleCause"),
            "throttledFraction": obj.get("throttledFraction"),
            "utilization": obj.get("utilization"),
            "vendor": obj.get("vendor"),
            "xidErrors": obj.get("xidErrors")
        })
        return _obj


