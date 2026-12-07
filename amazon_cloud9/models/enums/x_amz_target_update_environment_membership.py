from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEnvironmentMembership(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UPDATE_ENVIRONMENT_MEMBERSHIP = "AWSCloud9WorkspaceManagementService.UpdateEnvironmentMembership"

    __str__ = str.__str__


XAmzTargetUpdateEnvironmentMembershipOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEnvironmentMembership | str, open_enum_validator(XAmzTargetUpdateEnvironmentMembership)
]
