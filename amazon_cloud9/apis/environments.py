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
from ..errors.create_environment_ec2_error import CreateEnvironmentEc2ErrorBody, create_environment_ec2_error_mapper
from ..errors.delete_environment_error import DeleteEnvironmentErrorBody, delete_environment_error_mapper
from ..errors.describe_environments_error import DescribeEnvironmentsErrorBody, describe_environments_error_mapper
from ..errors.list_environments_error import ListEnvironmentsErrorBody, list_environments_error_mapper
from ..errors.update_environment_error import UpdateEnvironmentErrorBody, update_environment_error_mapper
from ..models.enums.x_amz_target_aws_cloud9_environments_api import XAmzTargetAwsCloud9EnvironmentsApiOrStr
from ..models.enums.x_amz_target_create_environment_ec2 import XAmzTargetCreateEnvironmentEc2OrStr
from ..models.enums.x_amz_target_describe_environments import XAmzTargetDescribeEnvironmentsOrStr
from ..models.enums.x_amz_target_list_environments import XAmzTargetListEnvironmentsOrStr
from ..models.enums.x_amz_target_update_environment import XAmzTargetUpdateEnvironmentOrStr
from ..server.server import Server


class Environments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnvironmentsWithRawResponse(client, server, auth)

    def create_environment_ec2(
        self, x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance,
        and then connects from the instance to the environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_environment_ec2(x_amz_target, request_options=request_options))

    def delete_environment(
        self,
        x_amz_target: XAmzTargetAwsCloud9EnvironmentsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an Cloud9 development environment. If an Amazon EC2 instance is connected to the environment, also
        terminates the instance. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can
        continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_environment(x_amz_target, request_options=request_options))

    def describe_environments(
        self, x_amz_target: XAmzTargetDescribeEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about Cloud9 development environments. Cloud9 is no longer available to new customers.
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
        return unwrap(self._with_raw_response.describe_environments(x_amz_target, request_options=request_options))

    def list_environments(
        self, x_amz_target: XAmzTargetListEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of Cloud9 development environment identifiers. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more" Cloud9 is no longer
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
        return unwrap(self._with_raw_response.list_environments(x_amz_target, request_options=request_options))

    def update_environment(
        self, x_amz_target: XAmzTargetUpdateEnvironmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Changes the settings of an existing Cloud9 development environment. Cloud9 is no longer available to new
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
        return unwrap(self._with_raw_response.update_environment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EnvironmentsWithRawResponse:
        return self._with_raw_response


class AsyncEnvironments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnvironmentsWithRawResponse(client, server, auth)

    async def create_environment_ec2(
        self,
        x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance,
        and then connects from the instance to the environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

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
            await self._with_raw_response.create_environment_ec2(x_amz_target, request_options=request_options)
        )

    async def delete_environment(
        self,
        x_amz_target: XAmzTargetAwsCloud9EnvironmentsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an Cloud9 development environment. If an Amazon EC2 instance is connected to the environment, also
        terminates the instance. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can
        continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConflictException; ForbiddenException; LimitExceededException;
                NotFoundException; TooManyRequestsException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_environment(x_amz_target, request_options=request_options))

    async def describe_environments(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about Cloud9 development environments. Cloud9 is no longer available to new customers.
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
            await self._with_raw_response.describe_environments(x_amz_target, request_options=request_options)
        )

    async def list_environments(
        self, x_amz_target: XAmzTargetListEnvironmentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of Cloud9 development environment identifiers. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more" Cloud9 is no longer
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
        return unwrap(await self._with_raw_response.list_environments(x_amz_target, request_options=request_options))

    async def update_environment(
        self,
        x_amz_target: XAmzTargetUpdateEnvironmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the settings of an existing Cloud9 development environment. Cloud9 is no longer available to new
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
        return unwrap(await self._with_raw_response.update_environment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEnvironmentsWithRawResponse:
        return self._with_raw_response


class EnvironmentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment_ec2(
        self, x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEnvironmentEc2ErrorBody]:
        """Creates an Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance,
        and then connects from the instance to the environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEnvironmentEC2"),
            headers=[
                param[XAmzTargetCreateEnvironmentEc2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_environment_ec2_error_mapper,
            request_options=request_options,
        )

    def delete_environment(
        self,
        x_amz_target: XAmzTargetAwsCloud9EnvironmentsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEnvironmentErrorBody]:
        """Deletes an Cloud9 development environment. If an Amazon EC2 instance is connected to the environment, also
        terminates the instance. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can
        continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEnvironment"),
            headers=[
                param[XAmzTargetAwsCloud9EnvironmentsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_environment_error_mapper,
            request_options=request_options,
        )

    def describe_environments(
        self, x_amz_target: XAmzTargetDescribeEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeEnvironmentsErrorBody]:
        """Gets information about Cloud9 development environments. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEnvironments"),
            headers=[
                param[XAmzTargetDescribeEnvironmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_environments_error_mapper,
            request_options=request_options,
        )

    def list_environments(
        self, x_amz_target: XAmzTargetListEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEnvironmentsErrorBody]:
        """Gets a list of Cloud9 development environment identifiers. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more" Cloud9 is no longer
        available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEnvironments"),
            headers=[
                param[XAmzTargetListEnvironmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_environments_error_mapper,
            request_options=request_options,
        )

    def update_environment(
        self, x_amz_target: XAmzTargetUpdateEnvironmentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateEnvironmentErrorBody]:
        """Changes the settings of an existing Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEnvironment"),
            headers=[
                param[XAmzTargetUpdateEnvironmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_environment_error_mapper,
            request_options=request_options,
        )


class AsyncEnvironmentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment_ec2(
        self,
        x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEnvironmentEc2ErrorBody]:
        """Creates an Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance,
        and then connects from the instance to the environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateEnvironmentEC2"),
            headers=[
                param[XAmzTargetCreateEnvironmentEc2OrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_environment_ec2_error_mapper,
            request_options=request_options,
        )

    async def delete_environment(
        self,
        x_amz_target: XAmzTargetAwsCloud9EnvironmentsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEnvironmentErrorBody]:
        """Deletes an Cloud9 development environment. If an Amazon EC2 instance is connected to the environment, also
        terminates the instance. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can
        continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEnvironment"),
            headers=[
                param[XAmzTargetAwsCloud9EnvironmentsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_environment_error_mapper,
            request_options=request_options,
        )

    async def describe_environments(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEnvironmentsErrorBody]:
        """Gets information about Cloud9 development environments. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEnvironments"),
            headers=[
                param[XAmzTargetDescribeEnvironmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_environments_error_mapper,
            request_options=request_options,
        )

    async def list_environments(
        self, x_amz_target: XAmzTargetListEnvironmentsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEnvironmentsErrorBody]:
        """Gets a list of Cloud9 development environment identifiers. Cloud9 is no longer available to new customers.
        Existing customers of Cloud9 can continue to use the service as normal. Learn more" Cloud9 is no longer
        available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEnvironments"),
            headers=[
                param[XAmzTargetListEnvironmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_environments_error_mapper,
            request_options=request_options,
        )

    async def update_environment(
        self,
        x_amz_target: XAmzTargetUpdateEnvironmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateEnvironmentErrorBody]:
        """Changes the settings of an existing Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEnvironment"),
            headers=[
                param[XAmzTargetUpdateEnvironmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_environment_error_mapper,
            request_options=request_options,
        )
