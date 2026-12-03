# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.addon_configuration_field import AddonConfigurationField
from astropulse._generated.models.cpu_architecture import CPUArchitecture
from astropulse._generated.models.training_checkpointing import TrainingCheckpointing
from astropulse._generated.models.training_recipe_base_model import TrainingRecipeBaseModel
from astropulse._generated.models.training_recipe_dataset import TrainingRecipeDataset
from astropulse._generated.models.training_recipe_dataset_format import TrainingRecipeDatasetFormat
from astropulse._generated.models.training_recipe_defaults import TrainingRecipeDefaults
from astropulse._generated.models.training_recipe_method import TrainingRecipeMethod
from astropulse._generated.models.training_recipe_weight_format import TrainingRecipeWeightFormat
from astropulse._generated.models.training_recipe_weights import TrainingRecipeWeights
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class TrainingRecipe(BaseModel):
    """
    TrainingRecipe
    """ # noqa: E501
    architectures: Optional[List[CPUArchitecture]] = Field(default=None, description="architectures are the node architectures the recipe's image runs on; a run is refused on a cluster with none of them. Absent when the recipe declares none, so it is not checked.")
    base_model_weight_formats: Optional[List[TrainingRecipeWeightFormat]] = Field(default=None, description="baseModelWeightFormats are the weight file formats a run of the recipe downloads and loads its base model from; a Hugging Face model without weights in one of them is refused.", alias="baseModelWeightFormats")
    checkpointing: Optional[TrainingCheckpointing] = Field(default=None, description="checkpointing is what the recipe's runs do when they stop and start again. A `Resumable` recipe's runs resume from their latest checkpoint, so they may take `Spot` capacity and `resumeFrom`.")
    dataset_formats: Optional[List[TrainingRecipeDatasetFormat]] = Field(default=None, description="datasetFormats are the dataset formats the recipe reads.", alias="datasetFormats")
    defaults: Optional[TrainingRecipeDefaults] = Field(default=None, description="defaults is what a run gets for the `resources`, `maxDuration` and `workspace` it leaves out.")
    description: Optional[StrictStr] = Field(default=None, description="description is what the recipe does, in its own words.")
    label: Optional[StrictStr] = Field(default=None, description="label is the recipe's name for people.")
    method: Optional[TrainingRecipeMethod] = Field(default=None, description="method is the training method the recipe runs.")
    name: Optional[StrictStr] = Field(default=None, description="name is what `source.training.recipe.name` names, such as `sft`.")
    recommended: Optional[StrictBool] = Field(default=None, description="recommended is true for the recipe the cluster's platform team recommends. At most one recipe on a cluster is recommended; when several claim it, none is.")
    sample_dataset: Optional[TrainingRecipeDataset] = Field(default=None, description="sampleDataset is a dataset in a format the recipe reads, to try a first run with; absent when the recipe offers none.", alias="sampleDataset")
    settings: Optional[List[AddonConfigurationField]] = Field(default=None, description="settings are what `source.training.recipe.settings` may set, each keyed by its `path`, in the shape the add-on and source catalog describe a setting; absent when the recipe takes none.")
    suggested_base_models: Optional[List[TrainingRecipeBaseModel]] = Field(default=None, description="suggestedBaseModels are base models the recipe suggests a run start from, in the recipe's order; absent when it suggests none.", alias="suggestedBaseModels")
    summary: Optional[StrictStr] = Field(default=None, description="summary says in one sentence of at most 80 characters what the recipe is for, in its own words; absent when the recipe gives none.")
    weights: Optional[TrainingRecipeWeights] = Field(default=None, description="weights is what the recipe trains: every weight of the model, or an adapter it merges into them; the run's artifact is a full model either way.")
    __properties: ClassVar[List[str]] = ["architectures", "baseModelWeightFormats", "checkpointing", "datasetFormats", "defaults", "description", "label", "method", "name", "recommended", "sampleDataset", "settings", "suggestedBaseModels", "summary", "weights"]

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
        """Create an instance of TrainingRecipe from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of defaults
        if self.defaults:
            _dict['defaults'] = self.defaults.to_dict()
        # override the default output from pydantic by calling `to_dict()` of sample_dataset
        if self.sample_dataset:
            _dict['sampleDataset'] = self.sample_dataset.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in settings (list)
        _items = []
        if self.settings:
            for _item_settings in self.settings:
                if _item_settings:
                    _items.append(_item_settings.to_dict())
            _dict['settings'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in suggested_base_models (list)
        _items = []
        if self.suggested_base_models:
            for _item_suggested_base_models in self.suggested_base_models:
                if _item_suggested_base_models:
                    _items.append(_item_suggested_base_models.to_dict())
            _dict['suggestedBaseModels'] = _items
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of TrainingRecipe from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "architectures": obj.get("architectures"),
            "baseModelWeightFormats": obj.get("baseModelWeightFormats"),
            "checkpointing": obj.get("checkpointing"),
            "datasetFormats": obj.get("datasetFormats"),
            "defaults": TrainingRecipeDefaults.from_dict(obj["defaults"]) if obj.get("defaults") is not None else None,
            "description": obj.get("description"),
            "label": obj.get("label"),
            "method": obj.get("method"),
            "name": obj.get("name"),
            "recommended": obj.get("recommended"),
            "sampleDataset": TrainingRecipeDataset.from_dict(obj["sampleDataset"]) if obj.get("sampleDataset") is not None else None,
            "settings": [AddonConfigurationField.from_dict(_item) for _item in obj["settings"]] if obj.get("settings") is not None else None,
            "suggestedBaseModels": [TrainingRecipeBaseModel.from_dict(_item) for _item in obj["suggestedBaseModels"]] if obj.get("suggestedBaseModels") is not None else None,
            "summary": obj.get("summary"),
            "weights": obj.get("weights")
        })
        return _obj


