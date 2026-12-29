# coding: utf-8

"""
    Generated from the AstroPulse API document by OpenAPI Generator. Do not edit by hand:
    run scripts/generate.sh.
"""  # noqa: E501


from __future__ import annotations
import pprint
import re  # noqa: F401
import json

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from typing import Any, ClassVar, Dict, List, Optional
from astropulse._generated.models.image_scan_finding import ImageScanFinding
from astropulse._generated.models.scan_finding_owner import ScanFindingOwner
from astropulse._generated.models.scan_findings_image_not_scanned import ScanFindingsImageNotScanned
from astropulse._generated.models.scan_findings_severity_counts import ScanFindingsSeverityCounts
from astropulse._generated.models.workload_kind import WorkloadKind
from typing import Optional, Set
from typing_extensions import Self
from pydantic_core import to_jsonable_python

class WorkloadScanFinding(BaseModel):
    """
    WorkloadScanFinding
    """ # noqa: E501
    container_count: Optional[StrictInt] = Field(default=None, description="containerCount is how many scanned containers the workload has; more than the number of `images` when containers share an image.", alias="containerCount")
    counts: Optional[ScanFindingsSeverityCounts] = Field(default=None, description="counts are the vulnerabilities in the workload by severity: the sum of `images[].counts`, each image counted once however many containers run it.")
    images: Optional[List[ImageScanFinding]] = Field(default=None, description="images are the vulnerabilities in each of the workload's images; absent when no per-image result is available.")
    kind: Optional[WorkloadKind] = Field(default=None, description="kind is the kind of Kubernetes object that runs the workload; absent for one the API does not define.")
    name: Optional[StrictStr] = Field(default=None, description="name is the name of the workload.")
    namespace: Optional[StrictStr] = Field(default=None, description="namespace is the namespace the workload runs in.")
    not_scanned: Optional[List[ScanFindingsImageNotScanned]] = Field(default=None, description="notScanned are the workload's images with no scan result, and why; `counts` leave them out, so their vulnerabilities are unknown, not zero. The first workload of an application also names the images of its workloads that have no result at all. Absent when every image has a result.", alias="notScanned")
    owner: Optional[ScanFindingOwner] = Field(default=None, description="owner is the application or add-on the workload belongs to; absent when it belongs to neither.")
    __properties: ClassVar[List[str]] = ["containerCount", "counts", "images", "kind", "name", "namespace", "notScanned", "owner"]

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
        """Create an instance of WorkloadScanFinding from a JSON string"""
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
        # override the default output from pydantic by calling `to_dict()` of counts
        if self.counts:
            _dict['counts'] = self.counts.to_dict()
        # override the default output from pydantic by calling `to_dict()` of each item in images (list)
        _items = []
        if self.images:
            for _item_images in self.images:
                if _item_images:
                    _items.append(_item_images.to_dict())
            _dict['images'] = _items
        # override the default output from pydantic by calling `to_dict()` of each item in not_scanned (list)
        _items = []
        if self.not_scanned:
            for _item_not_scanned in self.not_scanned:
                if _item_not_scanned:
                    _items.append(_item_not_scanned.to_dict())
            _dict['notScanned'] = _items
        # override the default output from pydantic by calling `to_dict()` of owner
        if self.owner:
            _dict['owner'] = self.owner.to_dict()
        return _dict

    @classmethod
    def from_dict(cls, obj: Optional[Dict[str, Any]]) -> Optional[Self]:
        """Create an instance of WorkloadScanFinding from a dict"""
        if obj is None:
            return None

        if not isinstance(obj, dict):
            return cls.model_validate(obj)

        _obj = cls.model_validate({
            "containerCount": obj.get("containerCount"),
            "counts": ScanFindingsSeverityCounts.from_dict(obj["counts"]) if obj.get("counts") is not None else None,
            "images": [ImageScanFinding.from_dict(_item) for _item in obj["images"]] if obj.get("images") is not None else None,
            "kind": obj.get("kind"),
            "name": obj.get("name"),
            "namespace": obj.get("namespace"),
            "notScanned": [ScanFindingsImageNotScanned.from_dict(_item) for _item in obj["notScanned"]] if obj.get("notScanned") is not None else None,
            "owner": ScanFindingOwner.from_dict(obj["owner"]) if obj.get("owner") is not None else None
        })
        return _obj


