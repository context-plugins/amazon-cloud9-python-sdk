from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.permissions import PermissionsOrStr


class CreateEnvironmentMembershipRequest(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The ID of the environment that contains the environment member you want to add."""

    user_arn: str = Field(alias="userArn")
    """The Amazon Resource Name (ARN) of the environment member you want to add."""

    permissions: PermissionsOrStr
    """The type of environment member permissions you want to associate with this environment member. Available values
    include: read-only: Has read-only access to the environment. read-write: Has read-write access to the
    environment."""


class CreateEnvironmentMembershipRequestDict(TypedDict):
    environment_id: str
    user_arn: str
    permissions: PermissionsOrStr
