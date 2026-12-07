from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCloud9EnvironmentsApi(str, Enum):
    AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DELETE_ENVIRONMENT = "AWSCloud9WorkspaceManagementService.DeleteEnvironment"

    __str__ = str.__str__


XAmzTargetAwsCloud9EnvironmentsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCloud9EnvironmentsApi | str, open_enum_validator(XAmzTargetAwsCloud9EnvironmentsApi)
]
