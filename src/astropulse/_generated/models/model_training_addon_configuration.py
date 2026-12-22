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
from astropulse._generated.models.addon_bucket import AddonBucket
from astropulse._generated.models.addon_workload_identity import AddonWorkloadIdentity
from astropulse._generated.models.cloud_access_mode import CloudAccessMode
from astropulse._generated.models.model_training_addon_egress import ModelTrainingAddonEgress
from astropulse._generated.models.model_training_addon_execution import ModelTrainingAddonExecution
from astropulse._generated.models.model_training_addon_output import ModelTrainingAddonOutput
from astropulse._generated.models.model_training_addon_packages import ModelTrainingAddonPackages
from astropulse._generated.models.model_training_addon_workspace import ModelTrainingAddonWorkspace
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ModelTrainingAddonConfiguration(BaseModel):
    """
    ModelTrainingAddonConfiguration
    """ # noqa: E501
    buckets: Optional[List[AddonBucket]] = Field(default=None, description="buckets are the bucket folders runs read their base model and dataset from, at most 10; `output`'s bucket needs no entry. On a cluster AstroPulse created, with no `identity` set, AstroPulse creates the identity runs read and publish as, allowed only these folders and `output`'s bucket.")
    cloud_access: Optional[CloudAccessMode] = Field(default=None, description="cloudAccess is how a run's bucket steps sign in to private storage. Left out, it is `Identity` when `identity` is set, `Secret` when `secretRef` is set, and `None` otherwise.", alias="cloudAccess")
    egress: Optional[ModelTrainingAddonEgress] = Field(default=None, description="egress limits where a run's pods connect: web traffic only to `hosts`, through the add-on's egress proxy, and other traffic only to `cidrs`. The cluster must enforce network policies. Left out, a run's pods connect anywhere.")
    execution: Optional[ModelTrainingAddonExecution] = Field(default=None, description="execution is how training runs retry their steps and stop their nodes. A run restarts after its code fails up to its own `maxRestarts` times, 3 when it sets none. Left out, every setting's default.")
    identity: Optional[AddonWorkloadIdentity] = Field(default=None, description="identity is the cloud identity a run's bucket steps run as: the step that publishes its model, to write to `output`'s bucket, and the step that reads its base model and dataset from buckets of the identity's cloud. The training itself never runs as it.")
    output: Optional[ModelTrainingAddonOutput] = Field(default=None, description="output is where a run's model goes once the run succeeds. Left out with no `identity` set, on a cluster AstroPulse created whose cloud connection created a bucket for models, it goes to that bucket's `models` folder; otherwise it stays on the run's workspace.")
    packages: Optional[ModelTrainingAddonPackages] = Field(default=None, description="packages is where a run's nodes install the Python packages its recipe or its tracker needs before its code starts. Left out, from the add-on's default index.")
    secret_ref: Optional[StrictStr] = Field(default=None, description="secretRef is the name of a Secret in the add-on's namespace holding `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`, which a run's bucket steps sign in to `s3://` buckets with: the Secret the model-serving add-on takes, whose `serving.kserve.io/s3-endpoint` annotation names an S3-compatible service such as MinIO, Ceph or Cloudflare R2 in place of Amazon S3. It can't be combined with `identity`.", alias="secretRef")
    workspace: Optional[ModelTrainingAddonWorkspace] = Field(default=None, description="workspace is where training runs keep their files. Left out, an update keeps the storage already chosen, and a first install uses the cluster's one storage binding that outlives a node and can keep the models (a Shared one when they stay on the workspace), preferring the default storage class, or is refused, naming what to set.")
    __properties: ClassVar[List[str]] = ["buckets", "cloudAccess", "egress", "execution", "identity", "output", "packages", "secretRef", "workspace"]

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
        """Create an instance of ModelTrainingAddonConfiguration from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of each item in buckets (list)
        _items = []
        if self.buckets:
            for _item_buckets in self.buckets:
                if _item_buckets:
                    _items.append(_item_buckets.to_dict())
            _dict['buckets'] = _items
        # override the default output from pydantic by calling `to_dict()` of egress
        if self.egress:
            _dict['egress'] = self.egress.to_dict()
        # override the default output from pydantic by calling `to_dict()` of execution
        if self.execution:
            _dict['execution'] = self.execution.to_dict()
        # override the default output from pydantic by calling `to_dict()` of identity
        if self.identity:
            _dict['identity'] = self.identity.to_dict()
        # override the default output from pydantic by calling `to_dict()` of output
        if self.output:
            _dict['output'] = self.output.to_dict()
        # override the default output from pydantic by calling `to_dict()` of packages
        if self.packages:
            _dict['packages'] = self.packages.to_dict()
        # override the default output from pydantic by calling `to_dict()` of workspace
        if self.workspace:
            _dict['workspace'] = self.workspace.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ModelTrainingAddonConfiguration from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "buckets": [AddonBucket.from_dict(_item) for _item in obj["buckets"]] if obj.get("buckets") is not None else None,
            "cloudAccess": obj.get("cloudAccess"),
            "egress": ModelTrainingAddonEgress.from_dict(obj["egress"]) if obj.get("egress") is not None else None,
            "execution": ModelTrainingAddonExecution.from_dict(obj["execution"]) if obj.get("execution") is not None else None,
            "identity": AddonWorkloadIdentity.from_dict(obj["identity"]) if obj.get("identity") is not None else None,
            "output": ModelTrainingAddonOutput.from_dict(obj["output"]) if obj.get("output") is not None else None,
            "packages": ModelTrainingAddonPackages.from_dict(obj["packages"]) if obj.get("packages") is not None else None,
            "secretRef": obj.get("secretRef"),
            "workspace": ModelTrainingAddonWorkspace.from_dict(obj["workspace"]) if obj.get("workspace") is not None else None
        })
        return _obj


