from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalServerErrorExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    class_name: Optional[str] = Field(default=UNSET, alias="className")
    code: Optional[int] = UNSET


class InternalServerErrorExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    class_name: NotRequired[str]
    code: NotRequired[int]
