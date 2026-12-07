from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEnvironmentMembershipRequest(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The ID of the environment to delete the environment member from."""

    user_arn: str = Field(alias="userArn")
    """The Amazon Resource Name (ARN) of the environment member to delete from the environment."""


class DeleteEnvironmentMembershipRequestDict(TypedDict):
    environment_id: str
    user_arn: str
