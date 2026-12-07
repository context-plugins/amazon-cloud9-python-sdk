from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of environment. Valid values include the following: ec2: An Amazon Elastic Compute Cloud (Amazon EC2)
    instance connects to the environment. ssh: Your own server connects to the environment."""

    SSH = "ssh"
    EC2 = "ec2"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
