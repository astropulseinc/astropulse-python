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
from astropulse._generated.models.model_training_addon_output_bucket import ModelTrainingAddonOutputBucket
from astropulse._generated.models.model_training_addon_output_type import ModelTrainingAddonOutputType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelTrainingAddonOutput(BaseModel):
    """
    ModelTrainingAddonOutput
    """ # noqa: E501
    bucket: Optional[ModelTrainingAddonOutputBucket] = Field(default=None, description="bucket is the bucket folder runs copy their models to.")
    type: Optional[ModelTrainingAddonOutputType] = Field(default=None, description="type is where a run's model goes. Left out, it is `Bucket` when `bucket` is set. With neither set, on an EKS, GKE or AKS cluster AstroPulse created whose cloud connection created a bucket for models, a new install publishes to that bucket's `models` folder, shown in `bucket`; otherwise it is `Workspace`, which only a `Shared` workspace storage can serve.")
    __properties: ClassVar[List[str]] = ["bucket", "type"]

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
        """Create an instance of ModelTrainingAddonOutput from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of bucket
        if self.bucket:
            _dict['bucket'] = self.bucket.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ModelTrainingAddonOutput from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "bucket": ModelTrainingAddonOutputBucket.from_dict(obj["bucket"]) if obj.get("bucket") is not None else None,
            "type": obj.get("type")
        })
        return _obj


