from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_model import EnvironmentModel, EnvironmentModelDict


class DescribeEnvironmentsResult(SdkBaseModel):
    environments: Optional[list[EnvironmentModel]] = UNSET
    """Information about the environments that are returned."""


class DescribeEnvironmentsResultDict(TypedDict):
    environments: NotRequired[list[EnvironmentModelDict]]
