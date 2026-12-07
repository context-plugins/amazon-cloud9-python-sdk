from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEnvironmentRequest(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The ID of the environment to delete."""


class DeleteEnvironmentRequestDict(TypedDict):
    environment_id: str
