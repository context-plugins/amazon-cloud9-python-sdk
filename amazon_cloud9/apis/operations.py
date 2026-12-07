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
from ..errors.create_environment_ec22_error import CreateEnvironmentEc22ErrorBody, create_environment_ec22_error_mapper
from ..errors.describe_environment_status_error import (
    DescribeEnvironmentStatusErrorBody,
    describe_environment_status_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_create_environment_ec2 import XAmzTargetCreateEnvironmentEc2OrStr
from ..models.enums.x_amz_target_describe_environment_status import XAmzTargetDescribeEnvironmentStatusOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_environment_ec22(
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
        return unwrap(self._with_raw_response.create_environment_ec22(x_amz_target, request_options=request_options))

    def describe_environment_status(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets status information for an Cloud9 development environment. Cloud9 is no longer available to new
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
            self._with_raw_response.describe_environment_status(x_amz_target, request_options=request_options)
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of the tags associated with an Cloud9 development environment. Cloud9 is no longer available to
        new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; NotFoundException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more" Tags that you add to an Cloud9
        environment by using this method will NOT be automatically propagated to underlying resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConcurrentAccessException; NotFoundException InternalServerErrorException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConcurrentAccessException; NotFoundException InternalServerErrorException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_environment_ec22(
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
            await self._with_raw_response.create_environment_ec22(x_amz_target, request_options=request_options)
        )

    async def describe_environment_status(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets status information for an Cloud9 development environment. Cloud9 is no longer available to new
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
            await self._with_raw_response.describe_environment_status(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of the tags associated with an Cloud9 development environment. Cloud9 is no longer available to
        new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; NotFoundException InternalServerErrorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more" Tags that you add to an Cloud9
        environment by using this method will NOT be automatically propagated to underlying resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConcurrentAccessException; NotFoundException InternalServerErrorException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConcurrentAccessException; NotFoundException InternalServerErrorException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_environment_ec22(
        self, x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateEnvironmentEc22ErrorBody]:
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
            error_mapper=create_environment_ec22_error_mapper,
            request_options=request_options,
        )

    def describe_environment_status(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEnvironmentStatusErrorBody]:
        """Gets status information for an Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEnvironmentStatus"),
            headers=[
                param[XAmzTargetDescribeEnvironmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_environment_status_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets a list of the tags associated with an Cloud9 development environment. Cloud9 is no longer available to
        new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds tags to an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more" Tags that you add to an Cloud9
        environment by using this method will NOT be automatically propagated to underlying resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_environment_ec22(
        self,
        x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEnvironmentEc22ErrorBody]:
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
            error_mapper=create_environment_ec22_error_mapper,
            request_options=request_options,
        )

    async def describe_environment_status(
        self,
        x_amz_target: XAmzTargetDescribeEnvironmentStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEnvironmentStatusErrorBody]:
        """Gets status information for an Cloud9 development environment. Cloud9 is no longer available to new
        customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEnvironmentStatus"),
            headers=[
                param[XAmzTargetDescribeEnvironmentStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_environment_status_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets a list of the tags associated with an Cloud9 development environment. Cloud9 is no longer available to
        new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds tags to an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more" Tags that you add to an Cloud9
        environment by using this method will NOT be automatically propagated to underlying resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing
        customers of Cloud9 can continue to use the service as normal. Learn more"

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
