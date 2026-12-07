from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateEnvironmentEc2Result(SdkBaseModel):
    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment that was created."""


class CreateEnvironmentEc2ResultDict(TypedDict):
    environment_id: NotRequired[str]
