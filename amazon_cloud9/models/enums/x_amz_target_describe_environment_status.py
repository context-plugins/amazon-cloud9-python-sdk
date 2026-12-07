from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEnvironmentStatus(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENT_STATUS = "AWSCloud9WorkspaceManagementService.DescribeEnvironmentStatus"

    __str__ = str.__str__


XAmzTargetDescribeEnvironmentStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEnvironmentStatus | str, open_enum_validator(XAmzTargetDescribeEnvironmentStatus)
]
