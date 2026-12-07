from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeEnvironmentStatusRequest(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The ID of the environment to get status information about."""


class DescribeEnvironmentStatusRequestDict(TypedDict):
    environment_id: str
