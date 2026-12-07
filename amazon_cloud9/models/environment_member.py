from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.permissions_environment_member import PermissionsEnvironmentMemberOrStr


class EnvironmentMember(SdkBaseModel):
    permissions: PermissionsEnvironmentMemberOrStr
    """The type of environment member permissions associated with this environment member. Available values include:
    owner: Owns the environment. read-only: Has read-only access to the environment. read-write: Has read-write access
    to the environment."""

    user_id: str = Field(alias="userId")
    """The user ID in Identity and Access Management (IAM) of the environment member."""

    user_arn: str = Field(alias="userArn")
    """The Amazon Resource Name (ARN) of the environment member."""

    environment_id: str = Field(alias="environmentId")
    """The ID of the environment for the environment member."""

    last_access: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAccess")
    """The time, expressed in epoch time format, when the environment member last opened the environment."""


class EnvironmentMemberDict(TypedDict):
    permissions: PermissionsEnvironmentMemberOrStr
    user_id: str
    user_arn: str
    environment_id: str
    last_access: NotRequired[RFC3339DateTime]
