from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The name part of a tag."""

    value: str = Field(alias="Value")
    """The value part of a tag."""


class TagModelDict(TypedDict):
    key: str
    value: str
