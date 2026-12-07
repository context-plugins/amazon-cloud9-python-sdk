from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEnvironmentStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEnvironmentStatusError:
    def map(self, status_code: int, content: bytes) -> DescribeEnvironmentStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_environment_status_error_mapper: Final[
    ErrorMapper[DescribeEnvironmentStatusErrorBody]
] = _DescribeEnvironmentStatusError()
