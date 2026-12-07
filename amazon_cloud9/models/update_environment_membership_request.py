from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.permissions_update_environment_membership_request import PermissionsUpdateEnvironmentMembershipRequestOrStr


class UpdateEnvironmentMembershipRequest(SdkBaseModel):
    environment_id: str = Field(alias="environmentId")
    """The ID of the environment for the environment member whose settings you want to change."""

    user_arn: str = Field(alias="userArn")
    """The Amazon Resource Name (ARN) of the environment member whose settings you want to change."""

    permissions: PermissionsUpdateEnvironmentMembershipRequestOrStr
    """The replacement type of environment member permissions you want to associate with this environment member.
    Available values include: read-only: Has read-only access to the environment. read-write: Has read-write access to
    the environment."""


class UpdateEnvironmentMembershipRequestDict(TypedDict):
    environment_id: str
    user_arn: str
    permissions: PermissionsUpdateEnvironmentMembershipRequestOrStr
