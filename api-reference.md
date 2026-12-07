# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonCloud9Client](amazon_cloud9/client.py)

## EnvironmentMembership

> Source: [EnvironmentMembership](amazon_cloud9/apis/environment_membership.py)

<details>
<summary><code>def create_environment_membership(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an environment member to an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environment_membership.create_environment_membership(
        XAmzTarget.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_CREATE_ENVIRONMENT_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEnvironmentMembershipErrorBody
```

**Async**

```python
try:
    await async_client.environment_membership.create_environment_membership(
        XAmzTarget.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_CREATE_ENVIRONMENT_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEnvironmentMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_cloud9/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[CreateEnvironmentMembershipErrorBody](amazon_cloud9/errors/create_environment_membership_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_environment_membership(x_amz_target: XAmzTargetDeleteEnvironmentMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an environment member from a development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environment_membership.delete_environment_membership(
        XAmzTargetDeleteEnvironmentMembership.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DELETE_ENVIRONMENT_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEnvironmentMembershipErrorBody
```

**Async**

```python
try:
    await async_client.environment_membership.delete_environment_membership(
        XAmzTargetDeleteEnvironmentMembership.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DELETE_ENVIRONMENT_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEnvironmentMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEnvironmentMembershipOrStr](amazon_cloud9/models/enums/x_amz_target_delete_environment_membership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[DeleteEnvironmentMembershipErrorBody](amazon_cloud9/errors/delete_environment_membership_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_environment_memberships(x_amz_target: XAmzTargetDescribeEnvironmentMembershipsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about environment members for an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environment_membership.describe_environment_memberships(
        XAmzTargetDescribeEnvironmentMemberships.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENT_MEMBERSHIPS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEnvironmentMembershipsErrorBody
```

**Async**

```python
try:
    await async_client.environment_membership.describe_environment_memberships(
        XAmzTargetDescribeEnvironmentMemberships.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENT_MEMBERSHIPS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEnvironmentMembershipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEnvironmentMembershipsOrStr](amazon_cloud9/models/enums/x_amz_target_describe_environment_memberships.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[DescribeEnvironmentMembershipsErrorBody](amazon_cloud9/errors/describe_environment_memberships_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_environment_membership(x_amz_target: XAmzTargetUpdateEnvironmentMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the settings of an existing environment member for an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environment_membership.update_environment_membership(
        XAmzTargetUpdateEnvironmentMembership.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UPDATE_ENVIRONMENT_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnvironmentMembershipErrorBody
```

**Async**

```python
try:
    await async_client.environment_membership.update_environment_membership(
        XAmzTargetUpdateEnvironmentMembership.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UPDATE_ENVIRONMENT_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnvironmentMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEnvironmentMembershipOrStr](amazon_cloud9/models/enums/x_amz_target_update_environment_membership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[UpdateEnvironmentMembershipErrorBody](amazon_cloud9/errors/update_environment_membership_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Environments

> Source: [Environments](amazon_cloud9/apis/environments.py)

<details>
<summary><code>def create_environment_ec2(x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance, and then connects from the instance to the environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environments.create_environment_ec2(
        XAmzTargetCreateEnvironmentEc2.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_CREATE_ENVIRONMENT_EC2
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEnvironmentEc2ErrorBody
```

**Async**

```python
try:
    await async_client.environments.create_environment_ec2(
        XAmzTargetCreateEnvironmentEc2.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_CREATE_ENVIRONMENT_EC2
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEnvironmentEc2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEnvironmentEc2OrStr](amazon_cloud9/models/enums/x_amz_target_create_environment_ec2.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[CreateEnvironmentEc2ErrorBody](amazon_cloud9/errors/create_environment_ec2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_environment(x_amz_target: XAmzTargetAwsCloud9EnvironmentsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an Cloud9 development environment. If an Amazon EC2 instance is connected to the environment, also terminates the instance. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environments.delete_environment(
        XAmzTargetAwsCloud9EnvironmentsApi.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DELETE_ENVIRONMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEnvironmentErrorBody
```

**Async**

```python
try:
    await async_client.environments.delete_environment(
        XAmzTargetAwsCloud9EnvironmentsApi.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DELETE_ENVIRONMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCloud9EnvironmentsApiOrStr](amazon_cloud9/models/enums/x_amz_target_aws_cloud9_environments_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[DeleteEnvironmentErrorBody](amazon_cloud9/errors/delete_environment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_environments(x_amz_target: XAmzTargetDescribeEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about Cloud9 development environments. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environments.describe_environments(
        XAmzTargetDescribeEnvironments.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEnvironmentsErrorBody
```

**Async**

```python
try:
    await async_client.environments.describe_environments(
        XAmzTargetDescribeEnvironments.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEnvironmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEnvironmentsOrStr](amazon_cloud9/models/enums/x_amz_target_describe_environments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[DescribeEnvironmentsErrorBody](amazon_cloud9/errors/describe_environments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_environments(x_amz_target: XAmzTargetListEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of Cloud9 development environment identifiers. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more" Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environments.list_environments(
        XAmzTargetListEnvironments.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_LIST_ENVIRONMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEnvironmentsErrorBody
```

**Async**

```python
try:
    await async_client.environments.list_environments(
        XAmzTargetListEnvironments.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_LIST_ENVIRONMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEnvironmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEnvironmentsOrStr](amazon_cloud9/models/enums/x_amz_target_list_environments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[ListEnvironmentsErrorBody](amazon_cloud9/errors/list_environments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_environment(x_amz_target: XAmzTargetUpdateEnvironmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the settings of an existing Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.environments.update_environment(
        XAmzTargetUpdateEnvironment.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UPDATE_ENVIRONMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnvironmentErrorBody
```

**Async**

```python
try:
    await async_client.environments.update_environment(
        XAmzTargetUpdateEnvironment.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UPDATE_ENVIRONMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEnvironmentOrStr](amazon_cloud9/models/enums/x_amz_target_update_environment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[UpdateEnvironmentErrorBody](amazon_cloud9/errors/update_environment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cloud9/apis/operations.py)

<details>
<summary><code>def create_environment_ec22(x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance, and then connects from the instance to the environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.create_environment_ec22(
        XAmzTargetCreateEnvironmentEc2.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_CREATE_ENVIRONMENT_EC2
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEnvironmentEc22ErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_environment_ec22(
        XAmzTargetCreateEnvironmentEc2.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_CREATE_ENVIRONMENT_EC2
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEnvironmentEc22ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateEnvironmentEc2OrStr](amazon_cloud9/models/enums/x_amz_target_create_environment_ec2.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[CreateEnvironmentEc22ErrorBody](amazon_cloud9/errors/create_environment_ec22_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_environment_status(x_amz_target: XAmzTargetDescribeEnvironmentStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets status information for an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.describe_environment_status(
        XAmzTargetDescribeEnvironmentStatus.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENT_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEnvironmentStatusErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_environment_status(
        XAmzTargetDescribeEnvironmentStatus.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_DESCRIBE_ENVIRONMENT_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEnvironmentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeEnvironmentStatusOrStr](amazon_cloud9/models/enums/x_amz_target_describe_environment_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[DescribeEnvironmentStatusErrorBody](amazon_cloud9/errors/describe_environment_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of the tags associated with an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_tags_for_resource(
        XAmzTargetListTagsForResource.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_tags_for_resource(
        XAmzTargetListTagsForResource.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_cloud9/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_cloud9/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more" Tags that you add to an Cloud9 environment by using this method will NOT be automatically propagated to underlying resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.tag_resource(XAmzTargetTagResource.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.tag_resource(
        XAmzTargetTagResource.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_TAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_cloud9/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_cloud9/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from an Cloud9 development environment. Cloud9 is no longer available to new customers. Existing customers of Cloud9 can continue to use the service as normal. Learn more"

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.untag_resource(XAmzTargetUntagResource.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.untag_resource(
        XAmzTargetUntagResource.AWS_CLOUD9_WORKSPACE_MANAGEMENT_SERVICE_UNTAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_cloud9/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cloud9/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_cloud9/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_cloud9/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_cloud9/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cloud9/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

