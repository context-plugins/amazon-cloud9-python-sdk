from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_environment_membership_error import (
    CreateEnvironmentMembershipErrorBody,
    create_environment_membership_error_mapper,
)
from ..errors.delete_environment_membership_error import (
    DeleteEnvironmentMembershipErrorBody,
    delete_environment_membership_error_mapper,
)
from ..errors.describe_environment_memberships_error import (
    DescribeEnvironmentMembershipsErrorBody,
    describe_environment_memberships_error_mapper,
)
from ..errors.update_environment_membership_error import (
    UpdateEnvironmentMembershipErrorBody,
    update_environment_membership_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_environment_membership import XAmzTargetDeleteEnvironmentMembershipOrStr
from ..models.enums.x_amz_target_describe_environment_memberships import XAmzTargetDescribeEnvironmentMembershipsOrStr
from ..models.enums.x_amz_target_update_environment_membership import XAmzTargetUpdateEnvironmentMembershipOrStr
from ..server.server import Server


class EnvironmentMembership:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentMembershipWithRawResponse(client, server, auth)

    def create_environment_membership(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds an environment member to an Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_environment_membership(x_amz_target, request_options=request_options)
        )

    def delete_environment_membership(
        self,
        x_amz_target: XAmzTargetDeleteEnvironmentMembershipOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an environment member from a development environment. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_environment_membership(x_amz_target, request_options=request_options)
        )

    def describe_environment_memberships(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentMembershipsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about environment members for an Cloud9 development environment. Cloud9 is no longer
        available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_environment_memberships(x_amz_target, request_options=request_options)
        )

    def update_environment_membership(
        self,
        x_amz_target: XAmzTargetUpdateEnvironmentMembershipOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the settings of an existing environment member for an Cloud9 development environment. Cloud9 is no
        longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn
        more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_environment_membership(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EnvironmentMembershipWithRawResponse:
        return self._with_raw_response


class AsyncEnvironmentMembership:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentMembershipWithRawResponse(client, server, auth)

    async def create_environment_membership(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds an environment member to an Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_environment_membership(x_amz_target, request_options=request_options)
        )

    async def delete_environment_membership(
        self,
        x_amz_target: XAmzTargetDeleteEnvironmentMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an environment member from a development environment. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_environment_membership(x_amz_target, request_options=request_options)
        )

    async def describe_environment_memberships(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentMembershipsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about environment members for an Cloud9 development environment. Cloud9 is no longer
        available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_environment_memberships(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_environment_membership(
        self,
        x_amz_target: XAmzTargetUpdateEnvironmentMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the settings of an existing environment member for an Cloud9 development environment. Cloud9 is no
        longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn
        more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_environment_membership(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEnvironmentMembershipWithRawResponse:
        return self._with_raw_response


class EnvironmentMembershipWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment_membership(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEnvironmentMembershipErrorBody]:
        """Adds an environment member to an Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEnvironmentMembership"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_environment_membership_error_mapper,
            request_options=request_options,
        )

    def delete_environment_membership(
        self,
        x_amz_target: XAmzTargetDeleteEnvironmentMembershipOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEnvironmentMembershipErrorBody]:
        """Deletes an environment member from a development environment. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEnvironmentMembership"),
            headers=[
                param[XAmzTargetDeleteEnvironmentMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_environment_membership_error_mapper,
            request_options=request_options,
        )

    def describe_environment_memberships(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentMembershipsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEnvironmentMembershipsErrorBody]:
        """Gets information about environment members for an Cloud9 development environment. Cloud9 is no longer
        available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEnvironmentMemberships"),
            headers=[
                param[XAmzTargetDescribeEnvironmentMembershipsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_environment_memberships_error_mapper,
            request_options=request_options,
        )

    def update_environment_membership(
        self,
        x_amz_target: XAmzTargetUpdateEnvironmentMembershipOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnvironmentMembershipErrorBody]:
        """Changes the settings of an existing environment member for an Cloud9 development environment. Cloud9 is no
        longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn
        more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEnvironmentMembership"),
            headers=[
                param[XAmzTargetUpdateEnvironmentMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_environment_membership_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentMembershipWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment_membership(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEnvironmentMembershipErrorBody]:
        """Adds an environment member to an Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEnvironmentMembership"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_environment_membership_error_mapper,
            request_options=request_options,
        )

    async def delete_environment_membership(
        self,
        x_amz_target: XAmzTargetDeleteEnvironmentMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEnvironmentMembershipErrorBody]:
        """Deletes an environment member from a development environment. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEnvironmentMembership"),
            headers=[
                param[XAmzTargetDeleteEnvironmentMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_environment_membership_error_mapper,
            request_options=request_options,
        )

    async def describe_environment_memberships(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentMembershipsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEnvironmentMembershipsErrorBody]:
        """Gets information about environment members for an Cloud9 development environment. Cloud9 is no longer
        available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEnvironmentMemberships"),
            headers=[
                param[XAmzTargetDescribeEnvironmentMembershipsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_environment_memberships_error_mapper,
            request_options=request_options,
        )

    async def update_environment_membership(
        self,
        x_amz_target: XAmzTargetUpdateEnvironmentMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnvironmentMembershipErrorBody]:
        """Changes the settings of an existing environment member for an Cloud9 development environment. Cloud9 is no
        longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn
        more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEnvironmentMembership"),
            headers=[
                param[XAmzTargetUpdateEnvironmentMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_environment_membership_error_mapper,
            request_options=request_options,
        )
