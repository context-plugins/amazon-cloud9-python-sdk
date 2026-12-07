from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateEnvironmentEc2(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_CREATE_ENVIRONMENT_EC2 = "AWSCloud9WorkspaceManagementService.CreateEnvironmentEC2"

    __str__ = str.__str__


XAmzTargetCreateEnvironmentEc2OrStr: TypeAlias = Annotated[
    XAmzTargetCreateEnvironmentEc2 | str, open_enum_validator(XAmzTargetCreateEnvironmentEc2)
]
