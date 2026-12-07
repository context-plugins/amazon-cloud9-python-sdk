from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEnvironmentMemberships(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENT_MEMBERSHIPS = "AWSCloud9WorkspaceManagementService.DescribeEnvironmentMemberships"

    __str__ = str.__str__


XAmzTargetDescribeEnvironmentMembershipsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEnvironmentMemberships | str, open_enum_validator(XAmzTargetDescribeEnvironmentMemberships)
]
