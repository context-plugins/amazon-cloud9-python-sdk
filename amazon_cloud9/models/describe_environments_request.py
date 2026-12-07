from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeEnvironmentsRequest(SdkBaseModel):
    environment_ids: list[str] = Field(alias="environmentIds")
    """The IDs of individual environments to get information about."""


class DescribeEnvironmentsRequestDict(TypedDict):
    environment_ids: list[str]
