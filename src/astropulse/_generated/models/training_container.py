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
from astropulse._generated.models.training_checkpointing import TrainingCheckpointing
from astropulse._generated.models.training_code import TrainingCode
from astropulse._generated.models.training_env_var import TrainingEnvVar
from astropulse._generated.models.training_file import TrainingFile
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingContainer(BaseModel):
    """
    TrainingContainer
    """ # noqa: E501
    args: Optional[List[StrictStr]] = Field(default=None, description="args are the arguments passed to `command`.")
    checkpointing: Optional[TrainingCheckpointing] = Field(default=None, description="checkpointing says what the code does with the checkpoint directory in `ASTRO_CHECKPOINT_DIR`. `Spot` capacity needs `Resumable`. Omitted, `RestartOnly`.")
    code: Optional[TrainingCode] = Field(default=None, description="code is a Git repository the built-in runtime checks out before the run starts; the run sees its `path` at `/workspace/code` and runs its command there. A private repository is read through the organization's GitHub integration.")
    command: Optional[List[StrictStr]] = Field(default=None, description="command is what the run executes, one entry for each word, such as `torchrun`, then `train.py`. Omitted, the runtime's own command when it sets one, else the image's Entrypoint and Cmd, which the cluster reads at apply. When it exits with code 42, or writes a reason to the file `ASTRO_NO_RETRY_FILE` names, the run fails at once and is not restarted: do so when a retry cannot succeed, such as for unreadable data. It runs under the platform's node launcher, which installs the run's tracker client first.")
    env: Optional[List[TrainingEnvVar]] = Field(default=None, description="env are plain environment variables set on every node of the run. Their values are stored in plain records and shown in the application's history: a credential reaches a run only through the organization's integrations.")
    files: Optional[List[TrainingFile]] = Field(default=None, description="files are small files mounted under `/config`, 64 KiB in all.")
    image: Optional[StrictStr] = Field(default=None, description="image is the training image, as a container image reference with a tag (`registry.example.com/ml/train:2.1`) or a digest (`@sha256:<digest>`). Omitted, the runtime's own image runs `code`.")
    runtime: Optional[StrictStr] = Field(default='astro-pytorch', description="runtime is the training runtime that runs the code: the built-in PyTorch runtime, `astro-pytorch`, the built-in JAX runtime, `astro-jax`, or one the cluster reports, as the cluster's model-training add-on lists them in `modelTraining.runtimes`. Omitted, the built-in one.")
    __properties: ClassVar[List[str]] = ["args", "checkpointing", "code", "command", "env", "files", "image", "runtime"]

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
        """Create an instance of TrainingContainer from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of code
        if self.code:
            _dict['code'] = self.code.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in env (list)
        _items = []
        if self.env:
            for _item_env in self.env:
                if _item_env:
                    _items.append(_item_env.to_dict())
            _dict['env'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in files (list)
        _items = []
        if self.files:
            for _item_files in self.files:
                if _item_files:
                    _items.append(_item_files.to_dict())
            _dict['files'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TrainingContainer from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "args": obj.get("args"),
            "checkpointing": obj.get("checkpointing"),
            "code": TrainingCode.from_dict(obj["code"]) if obj.get("code") is not None else None,
            "command": obj.get("command"),
            "env": [TrainingEnvVar.from_dict(_item) for _item in obj["env"]] if obj.get("env") is not None else None,
            "files": [TrainingFile.from_dict(_item) for _item in obj["files"]] if obj.get("files") is not None else None,
            "image": obj.get("image"),
            "runtime": obj.get("runtime") if obj.get("runtime") is not None else 'astro-pytorch'
        })
        return _obj


