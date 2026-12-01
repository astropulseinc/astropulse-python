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
from astropulse._generated.models.addon_configuration_field import AddonConfigurationField
from astropulse._generated.models.application_source_starter import ApplicationSourceStarter
from astropulse._generated.models.application_source_variable import ApplicationSourceVariable
from astropulse._generated.models.source_type import SourceType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ApplicationSourceCatalogEntry(BaseModel):
    """
    ApplicationSourceCatalogEntry
    """ # noqa: E501
    configuration: Optional[List[AddonConfigurationField]] = Field(default=None, description="configuration is what this source type accepts under `configurationProperty`, flattened to dotted paths.")
    configuration_property: Optional[StrictStr] = Field(default=None, description="configurationProperty is the property under `source` this source type's settings are written under, such as `model`.", alias="configurationProperty")
    environment: Optional[List[ApplicationSourceVariable]] = Field(default=None, description="environment are the variables the platform sets for the code this source type runs, beside the ones the application sets; absent when it sets none.")
    shared_configuration: Optional[List[AddonConfigurationField]] = Field(default=None, description="sharedConfiguration lists the application settings written beside `source` that this source type takes: `namespace` and `syncType` for every source type, `externalAccess` for one that serves traffic and `resources` for an image, flattened to dotted paths, with the values this source type refuses marked unavailable.", alias="sharedConfiguration")
    starters: Optional[List[ApplicationSourceStarter]] = Field(default=None, description="starters are working sources of this type to start an application from, by name; absent when there are none.")
    type: Optional[SourceType] = Field(default=None, description="type is the source type, as `source.type` takes it.")
    __properties: ClassVar[List[str]] = ["configuration", "configurationProperty", "environment", "sharedConfiguration", "starters", "type"]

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
        """Create an instance of ApplicationSourceCatalogEntry from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in configuration (list)
        _items = []
        if self.configuration:
            for _item_configuration in self.configuration:
                if _item_configuration:
                    _items.append(_item_configuration.to_dict())
            _dict['configuration'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in environment (list)
        _items = []
        if self.environment:
            for _item_environment in self.environment:
                if _item_environment:
                    _items.append(_item_environment.to_dict())
            _dict['environment'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in shared_configuration (list)
        _items = []
        if self.shared_configuration:
            for _item_shared_configuration in self.shared_configuration:
                if _item_shared_configuration:
                    _items.append(_item_shared_configuration.to_dict())
            _dict['sharedConfiguration'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in starters (list)
        _items = []
        if self.starters:
            for _item_starters in self.starters:
                if _item_starters:
                    _items.append(_item_starters.to_dict())
            _dict['starters'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ApplicationSourceCatalogEntry from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "configuration": [AddonConfigurationField.from_dict(_item) for _item in obj["configuration"]] if obj.get("configuration") is not None else None,
            "configurationProperty": obj.get("configurationProperty"),
            "environment": [ApplicationSourceVariable.from_dict(_item) for _item in obj["environment"]] if obj.get("environment") is not None else None,
            "sharedConfiguration": [AddonConfigurationField.from_dict(_item) for _item in obj["sharedConfiguration"]] if obj.get("sharedConfiguration") is not None else None,
            "starters": [ApplicationSourceStarter.from_dict(_item) for _item in obj["starters"]] if obj.get("starters") is not None else None,
            "type": obj.get("type")
        })
        return _obj


