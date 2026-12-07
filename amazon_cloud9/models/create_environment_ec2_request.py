from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_type import ConnectionTypeOrStr
from .tag_model import TagModel, TagModelDict


class CreateEnvironmentEc2Request(SdkBaseModel):
    name: str
    """The name of the environment to create. This name is visible to other IAM users in the same Amazon Web Services
    account."""

    description: Optional[str] = UNSET
    """The description of the environment to create."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive string that helps Cloud9 to ensure this operation completes no more than one time. For
    more information, see Client Tokens in the Amazon EC2 API Reference."""

    instance_type: str = Field(alias="instanceType")
    """The type of instance to connect to the environment (for example, t2.micro)."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="subnetId")
    """The ID of the subnet in Amazon VPC that Cloud9 will use to communicate with the Amazon EC2 instance."""

    image_id: str = Field(alias="imageId")
    """The identifier for the Amazon Machine Image (AMI) that's used to create the EC2 instance. To choose an AMI for
    the instance, you must specify a valid AMI alias or a valid Amazon EC2 Systems Manager (SSM) path. We recommend
    using Amazon Linux 2023 as the AMI to create your environment as it is fully supported. From December 16, 2024,
    Ubuntu 18.04 will be removed from the list of available imageIds for Cloud9. This change is necessary as Ubuntu
    18.04 has ended standard support on May 31, 2023. This change will only affect direct API consumers, and not Cloud9
    console users. Since Ubuntu 18.04 has"""

    automatic_stop_time_minutes: Optional[int] = Field(default=UNSET, alias="automaticStopTimeMinutes")
    """The number of minutes until the running instance is shut down after the environment has last been used."""

    owner_arn: Optional[str] = Field(default=UNSET, alias="ownerArn")
    """The Amazon Resource Name (ARN) of the environment owner. This ARN can be the ARN of any IAM principal. If this
    value is not specified, the ARN defaults to this environment's creator."""

    tags: Optional[list[TagModel]] = UNSET
    """An array of key-value pairs that will be associated with the new Cloud9 development environment."""

    connection_type: Optional[ConnectionTypeOrStr] = Field(default=UNSET, alias="connectionType")
    """The connection type used for connecting to an Amazon EC2 environment. Valid values are CONNECT_SSH (default) and
    CONNECT_SSM (connected through Amazon EC2 Systems Manager). For more information, see Accessing no-ingress EC2
    instances with Amazon EC2 Systems Manager in the Cloud9 User Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateEnvironmentEc2RequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    client_request_token: NotRequired[str]
    instance_type: str
    subnet_id: NotRequired[str]
    image_id: str
    automatic_stop_time_minutes: NotRequired[int]
    owner_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    connection_type: NotRequired[ConnectionTypeOrStr]
    dry_run: NotRequired[bool]
