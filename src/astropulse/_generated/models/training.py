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
from typing_extensions import Annotated
from astropulse._generated.models.training_container import TrainingContainer
from astropulse._generated.models.training_input import TrainingInput
from astropulse._generated.models.training_resources import TrainingResources
from astropulse._generated.models.training_resume_from import TrainingResumeFrom
from astropulse._generated.models.training_run_recipe import TrainingRunRecipe
from astropulse._generated.models.training_tracking import TrainingTracking
from astropulse._generated.models.training_type import TrainingType
from astropulse._generated.models.training_workspace import TrainingWorkspace
from astropulse._generated.models.workload_queue import WorkloadQueue
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class Training(BaseModel):
    """
    Training
    """ # noqa: E501
    base_model: Optional[TrainingInput] = Field(default=None, description="baseModel is the model training starts from, read to `/workspace/model` before the run starts. Required when `type` is `Recipe`; otherwise, omitted, nothing is read there.", alias="baseModel")
    container: Optional[TrainingContainer] = Field(default=None, description="container is your own training image or code and the command that runs it, set when `type` is `Container`.")
    dataset: Optional[TrainingInput] = Field(default=None, description="dataset is the training data, read to `/workspace/data` before the run starts. Required when `type` is `Recipe`; otherwise, omitted, nothing is read there.")
    max_duration: Optional[StrictStr] = Field(default=None, description="maxDuration is how long the run's code may run, summed across its restarts, before the run is stopped and fails, such as 24h, 90m or 2160h, from 1s to 8760h (365 days); reading its inputs before and publishing its model after do not count, nor does waiting for nodes, and a run stops once twice maxDuration plus 24h10m has passed since the cluster last admitted it. Omitted, a `Recipe` run takes its recipe's default and a `Container` run takes 24h.", alias="maxDuration")
    max_restarts: Optional[Annotated[int, Field(strict=True, ge=0)]] = Field(default=3, description="maxRestarts is how many times the run may restart after a failure, such as its code exiting with an error or running out of memory, or its node running low on memory, disk or process IDs and stopping a node pod, before it is stopped and fails. A restart after the cluster took a node away (a drain, a preemption, a Spot reclaim, a lost node) counts none when that node's failure ended the attempt, but counts when another node's failure ended it first, and one after a requeue counts none. From 0 up to the model-training add-on's limit, which the dry run names; omitted, 3.", alias="maxRestarts")
    queue: Optional[WorkloadQueue] = Field(default=None, description="queue is the workload queue the run waits in for its resources, one the cluster's workload-queueing add-on declares. Omitted, the run is not queued.")
    recipe: Optional[TrainingRunRecipe] = Field(default=None, description="recipe is the training method to run, such as supervised fine-tuning, and the settings you give it. Set when `type` is `Recipe`.")
    resources: Optional[TrainingResources] = Field(default=None, description="resources is the hardware each node of the run gets and how many nodes it spans. Omitted, a recipe's resources for the base model's size; for a container, one node with no GPU.")
    resume_from: Optional[TrainingResumeFrom] = Field(default=None, description="resumeFrom is an earlier run of this application whose whole checkpoints folder is copied into this run's `ASTRO_CHECKPOINT_DIR` before it starts, so the code's own resume logic picks the checkpoint. It needs `container.checkpointing: Resumable`, or a recipe whose `checkpointing` is `Resumable`. Omitted, the run starts fresh.", alias="resumeFrom")
    tracking: Optional[TrainingTracking] = Field(default=None, description="tracking is the experiment tracker the run reports to, one the organization has connected as an integration. Omitted, the run reports to none.")
    type: Optional[TrainingType] = Field(default=None, description="type is where the training code comes from: a recipe the cluster offers, or your own container. Only the member it names is set.")
    workspace: Optional[TrainingWorkspace] = Field(default=None, description="workspace is the volume the run keeps its inputs, checkpoints and output on.")
    __properties: ClassVar[List[str]] = ["baseModel", "container", "dataset", "maxDuration", "maxRestarts", "queue", "recipe", "resources", "resumeFrom", "tracking", "type", "workspace"]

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
        """Create an instance of Training from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of base_model
        if self.base_model:
            _dict['baseModel'] = self.base_model.to_dict()
        # override the default output from pydantic by calling `to_dict()` of container
        if self.container:
            _dict['container'] = self.container.to_dict()
        # override the default output from pydantic by calling `to_dict()` of dataset
        if self.dataset:
            _dict['dataset'] = self.dataset.to_dict()
        # override the default output from pydantic by calling `to_dict()` of queue
        if self.queue:
            _dict['queue'] = self.queue.to_dict()
        # override the default output from pydantic by calling `to_dict()` of recipe
        if self.recipe:
            _dict['recipe'] = self.recipe.to_dict()
        # override the default output from pydantic by calling `to_dict()` of resources
        if self.resources:
            _dict['resources'] = self.resources.to_dict()
        # override the default output from pydantic by calling `to_dict()` of resume_from
        if self.resume_from:
            _dict['resumeFrom'] = self.resume_from.to_dict()
        # override the default output from pydantic by calling `to_dict()` of tracking
        if self.tracking:
            _dict['tracking'] = self.tracking.to_dict()
        # override the default output from pydantic by calling `to_dict()` of workspace
        if self.workspace:
            _dict['workspace'] = self.workspace.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of Training from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "baseModel": TrainingInput.from_dict(obj["baseModel"]) if obj.get("baseModel") is not None else None,
            "container": TrainingContainer.from_dict(obj["container"]) if obj.get("container") is not None else None,
            "dataset": TrainingInput.from_dict(obj["dataset"]) if obj.get("dataset") is not None else None,
            "maxDuration": obj.get("maxDuration"),
            "maxRestarts": obj.get("maxRestarts") if obj.get("maxRestarts") is not None else 3,
            "queue": WorkloadQueue.from_dict(obj["queue"]) if obj.get("queue") is not None else None,
            "recipe": TrainingRunRecipe.from_dict(obj["recipe"]) if obj.get("recipe") is not None else None,
            "resources": TrainingResources.from_dict(obj["resources"]) if obj.get("resources") is not None else None,
            "resumeFrom": TrainingResumeFrom.from_dict(obj["resumeFrom"]) if obj.get("resumeFrom") is not None else None,
            "tracking": TrainingTracking.from_dict(obj["tracking"]) if obj.get("tracking") is not None else None,
            "type": obj.get("type"),
            "workspace": TrainingWorkspace.from_dict(obj["workspace"]) if obj.get("workspace") is not None else None
        })
        return _obj


