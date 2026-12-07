from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_member import EnvironmentMember, EnvironmentMemberDict


class DescribeEnvironmentMembershipsResult(SdkBaseModel):
    memberships: Optional[list[EnvironmentMember]] = UNSET
    """Information about the environment members for the environment."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more than 25 items in the list, only the first 25 items are returned, along with a unique string
    called a next token. To get the next batch of items in the list, call this operation again, adding the next token to
    the call."""


class DescribeEnvironmentMembershipsResultDict(TypedDict):
    memberships: NotRequired[list[EnvironmentMemberDict]]
    next_token: NotRequired[str]
