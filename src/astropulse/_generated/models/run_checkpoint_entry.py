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
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class RunCheckpointEntry(BaseModel):
    """
    RunCheckpointEntry
    """ # noqa: E501
    complete: Optional[StrictBool] = Field(default=None, description="complete reports whether it is a folder holding the marker; absent when the run's runtime declares no marker. A complete folder with a step is a checkpoint a resumed run continues from.")
    name: Optional[StrictStr] = Field(default=None, description="name is the entry's name in the folder.")
    saved_at: Optional[datetime] = Field(default=None, description="savedAt is when it was saved: when its marker was written for a complete checkpoint, else when the entry last changed.", alias="savedAt")
    size_bytes: Optional[StrictInt] = Field(default=None, description="sizeBytes is what it holds on the workspace; absent for an entry the listing did not size, past the first 8 it lists.", alias="sizeBytes")
    step: Optional[StrictInt] = Field(default=None, description="step is N in a name checkpoint-N, as Hugging Face Transformers names its checkpoints, with a marker; absent otherwise.")
    __properties: ClassVar[List[str]] = ["complete", "name", "savedAt", "sizeBytes", "step"]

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
        """Create an instance of RunCheckpointEntry from a JSON string"""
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
        """Create an instance of RunCheckpointEntry from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "complete": obj.get("complete"),
            "name": obj.get("name"),
            "savedAt": obj.get("savedAt"),
            "sizeBytes": obj.get("sizeBytes"),
            "step": obj.get("step")
        })
        return _obj


