# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictBool
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.cost_price_sheet import CostPriceSheet
from astropulse._generated.models.eks_compute_mode import EKSComputeMode
from astropulse._generated.models.provisioner_type import ProvisionerType
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class ClusterInfrastructureEstimateRequest(BaseModel):
    """
    ClusterInfrastructureEstimateRequest
    """ # noqa: E501
    compute_mode: Optional[EKSComputeMode] = Field(default=None, description="An EKS cluster's compute mode, as `eks.computeMode` in the create request.", alias="computeMode")
    existing_network: Optional[StrictBool] = Field(default=None, description="The cluster is created in a network you name, whose gateways are your own.", alias="existingNetwork")
    price_sheet: CostPriceSheet = Field(description="Your rates, checked as the cost-visibility add-on checks them, so `cpuCoreHour` and `ramGbHour` are required. `cpuCoreHour`, `ramGbHour` and `gpuHour` price each machine type in `nodeRates`; `clusterManagementHour` prices the control plane; every other charge keeps its published price.", alias="priceSheet")
    private_cluster: Optional[StrictBool] = Field(default=None, description="A GKE cluster whose nodes have internal addresses only, as `gke.privateCluster`; other provisioners ignore it.", alias="privateCluster")
    provisioner: ProvisionerType = Field(description="The provisioner the cluster is created with.")
    __properties: ClassVar[List[str]] = ["computeMode", "existingNetwork", "priceSheet", "privateCluster", "provisioner"]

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
        """Create an instance of ClusterInfrastructureEstimateRequest from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of price_sheet
        if self.price_sheet:
            _dict['priceSheet'] = self.price_sheet.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of ClusterInfrastructureEstimateRequest from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "computeMode": obj.get("computeMode"),
            "existingNetwork": obj.get("existingNetwork"),
            "priceSheet": CostPriceSheet.from_dict(obj["priceSheet"]) if obj.get("priceSheet") is not None else None,
            "privateCluster": obj.get("privateCluster"),
            "provisioner": obj.get("provisioner")
        })
        return _obj


