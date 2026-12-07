from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEnvironments(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENTS = "AWSCloud9WorkspaceManagementService.DescribeEnvironments"

    __str__ = str.__str__


XAmzTargetDescribeEnvironmentsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEnvironments | str, open_enum_validator(XAmzTargetDescribeEnvironments)
]
