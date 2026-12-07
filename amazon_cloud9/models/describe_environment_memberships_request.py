from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permissions_describe_environment_memberships_request import (
    PermissionsDescribeEnvironmentMembershipsRequestOrStr,
)


class DescribeEnvironmentMembershipsRequest(SdkBaseModel):
    user_arn: Optional[str] = Field(default=UNSET, alias="userArn")
    """The Amazon Resource Name (ARN) of an individual environment member to get information about. If no value is
    specified, information about all environment members are returned."""

    environment_id: Optional[str] = Field(default=UNSET, alias="environmentId")
    """The ID of the environment to get environment member information about."""

    permissions: Optional[list[PermissionsDescribeEnvironmentMembershipsRequestOrStr]] = UNSET
    """The type of environment member permissions to get information about. Available values include: owner: Owns the
    environment. read-only: Has read-only access to the environment. read-write: Has read-write access to the
    environment. If no value is specified, information about all environment members are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """During a previous call, if there are more than 25 items in the list, only the first 25 items are returned, along
    with a unique string called a next token. To get the next batch of items in the list, call this operation again,
    adding the next token to the call. To get all of the items in the list, keep calling this operation with each
    subsequent next token that is returned, until no more next tokens are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of environment members to get information about."""


class DescribeEnvironmentMembershipsRequestDict(TypedDict):
    user_arn: NotRequired[str]
    environment_id: NotRequired[str]
    permissions: NotRequired[list[PermissionsDescribeEnvironmentMembershipsRequestOrStr]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
