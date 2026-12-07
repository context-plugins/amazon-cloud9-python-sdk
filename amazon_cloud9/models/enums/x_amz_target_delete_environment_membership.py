from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEnvironmentMembership(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DELETE_ENVIRONMENT_MEMBERSHIP = "AWSCloud9WorkspaceManagementService.DeleteEnvironmentMembership"

    __str__ = str.__str__


XAmzTargetDeleteEnvironmentMembershipOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEnvironmentMembership | str, open_enum_validator(XAmzTargetDeleteEnvironmentMembership)
]
