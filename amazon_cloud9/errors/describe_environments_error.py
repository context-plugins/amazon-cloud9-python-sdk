from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEnvironmentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEnvironmentsError:
    def map(self, status_code: int, content: bytes) -> DescribeEnvironmentsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_environments_error_mapper: Final[ErrorMapper[DescribeEnvironmentsErrorBody]] = _DescribeEnvironmentsError()
