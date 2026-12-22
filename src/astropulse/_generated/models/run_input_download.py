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
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class RunInputDownload(BaseModel):
    """
    RunInputDownload
    """ # noqa: E501
    var_field: Optional[StrictStr] = Field(default=None, description="field is the spec field that names the input, such as `source.training.dataset.uri`.", alias="field")
    fingerprint: Optional[StrictStr] = Field(default=None, description="fingerprint identifies the bucket files the run copied, `sha256:` and the digest of their sorted listing (path, size, and MD5 or modification time); absent for a Hugging Face input, and until the cluster reports it.")
    git_commit_sha: Optional[StrictStr] = Field(default=None, description="gitCommitSha is the commit of the Hugging Face repository the run downloads, in full hex: the one the cluster reported, else the one AstroPulse resolved when the version was applied. Absent for an input read from elsewhere, and while neither is known.", alias="gitCommitSha")
    label: Optional[StrictStr] = Field(default=None, description="label is the field's label, as the source's form shows it, such as `Base model`; absent when the form shows none.")
    value: Optional[StrictStr] = Field(default=None, description="value is where the input is read from, as the spec writes it, such as `hf://Qwen/Qwen3-0.6B` or `s3://acme-data/support/`, with any credential in it masked.")
    __properties: ClassVar[List[str]] = ["field", "fingerprint", "gitCommitSha", "label", "value"]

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
        """Create an instance of RunInputDownload from a JSON string"""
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
        """Create an instance of RunInputDownload from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "field": obj.get("field"),
            "fingerprint": obj.get("fingerprint"),
            "gitCommitSha": obj.get("gitCommitSha"),
            "label": obj.get("label"),
            "value": obj.get("value")
        })
        return _obj


