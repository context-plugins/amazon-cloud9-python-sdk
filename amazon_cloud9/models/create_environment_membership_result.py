from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .environment_member import EnvironmentMember, EnvironmentMemberDict


class CreateEnvironmentMembershipResult(SdkBaseModel):
    membership: EnvironmentMember


class CreateEnvironmentMembershipResultDict(TypedDict):
    membership: EnvironmentMemberDict
