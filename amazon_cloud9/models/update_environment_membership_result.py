from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_member import EnvironmentMember, EnvironmentMemberDict


class UpdateEnvironmentMembershipResult(SdkBaseModel):
    membership: Optional[EnvironmentMember] = UNSET


class UpdateEnvironmentMembershipResultDict(TypedDict):
    membership: NotRequired[EnvironmentMemberDict]
