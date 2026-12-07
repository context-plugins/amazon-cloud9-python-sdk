from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEnvironmentMembershipsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEnvironmentMembershipsError:
    def map(self, status_code: int, content: bytes) -> DescribeEnvironmentMembershipsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_environment_memberships_error_mapper: Final[
    ErrorMapper[DescribeEnvironmentMembershipsErrorBody]
] = _DescribeEnvironmentMembershipsError()
