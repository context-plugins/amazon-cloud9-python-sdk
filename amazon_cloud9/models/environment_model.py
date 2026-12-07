from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_type_environment import ConnectionTypeEnvironmentOrStr
from .enums.managed_credentials_status import ManagedCredentialsStatusOrStr
from .enums.type import TypeOrStr
from .environment_lifecycle import EnvironmentLifecycle, EnvironmentLifecycleDict


class EnvironmentModel(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the environment."""

    name: Optional[str] = UNSET
    """The name of the environment."""

    description: Optional[str] = UNSET
    """The description for the environment."""

    type_: TypeOrStr = Field(alias="type")
    """The type of environment. Valid values include the following: ec2: An Amazon Elastic Compute Cloud (Amazon EC2)
    instance connects to the environment. ssh: Your own server connects to the environment."""

    connection_type: Optional[ConnectionTypeEnvironmentOrStr] = Field(default=UNSET, alias="connectionType")
    """The connection type used for connecting to an Amazon EC2 environment. CONNECT_SSH is selected by default."""

    arn: str
    """The Amazon Resource Name (ARN) of the environment."""

    owner_arn: str = Field(alias="ownerArn")
    """The Amazon Resource Name (ARN) of the environment owner."""

    lifecycle: Optional[EnvironmentLifecycle] = UNSET
    managed_credentials_status: Optional[ManagedCredentialsStatusOrStr] = Field(
        default=UNSET, alias="managedCredentialsStatus"
    )
    """Describes the status of Amazon Web Services managed temporary credentials for the Cloud9 environment. Available
    values are: ENABLED_ON_CREATE ENABLED_BY_OWNER DISABLED_BY_DEFAULT DISABLED_BY_OWNER DISABLED_BY_COLLABORATOR
    PENDING_REMOVAL_BY_COLLABORATOR PENDING_REMOVAL_BY_OWNER FAILED_REMOVAL_BY_COLLABORATOR ENABLED_BY_OWNER
    DISABLED_BY_DEFAULT"""


class EnvironmentModelDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    type_: TypeOrStr
    connection_type: NotRequired[ConnectionTypeEnvironmentOrStr]
    arn: str
    owner_arn: str
    lifecycle: NotRequired[EnvironmentLifecycleDict]
    managed_credentials_status: NotRequired[ManagedCredentialsStatusOrStr]
