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
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.run_checkpoint_entry import RunCheckpointEntry
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class RunCheckpoints(BaseModel):
    """
    RunCheckpoints
    """ # noqa: E501
    entries: Optional[List[RunCheckpointEntry]] = Field(default=None, description="entries are the folder's entries, at most 32: with a marker, the highest step first, then the newest; without one, the newest first. Empty when it held none.")
    listed_at: Optional[datetime] = Field(default=None, description="listedAt is when the folder was listed.", alias="listedAt")
    marker: Optional[StrictStr] = Field(default=None, description="marker is the file whose presence makes a folder in it a complete checkpoint, as the run's runtime declares it; absent when it declares none, so no entry is judged complete.")
    message: Optional[StrictStr] = Field(default=None, description="message is the listing in words, written by the platform: the newest complete checkpoint with its step, size and save time, then when the folder was listed and how many of its entries are complete.")
    more_count: Optional[StrictInt] = Field(default=None, description="moreCount is how many entries the listing left out.", alias="moreCount")
    __properties: ClassVar[List[str]] = ["entries", "listedAt", "marker", "message", "moreCount"]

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
        """Create an instance of RunCheckpoints from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in entries (list)
        _items = []
        if self.entries:
            for _item_entries in self.entries:
                if _item_entries:
                    _items.append(_item_entries.to_dict())
            _dict['entries'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of RunCheckpoints from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "entries": [RunCheckpointEntry.from_dict(_item) for _item in obj["entries"]] if obj.get("entries") is not None else None,
            "listedAt": obj.get("listedAt"),
            "marker": obj.get("marker"),
            "message": obj.get("message"),
            "moreCount": obj.get("moreCount")
        })
        return _obj


