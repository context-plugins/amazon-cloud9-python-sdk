<!-- Generated file — do not edit; regenerated with the SDK. -->

# Environments — operations

Accessor: `client.environments` · Source: `amazon_cloud9/apis/environments.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environments.create_environment_ec2

- **Route**: `POST /#CreateEnvironmentEC2`
- **Auth**: `sigv4`
- **Signature**: `def create_environment_ec2(x_amz_target: XAmzTargetCreateEnvironmentEc2OrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEnvironmentEc2ErrorBody]`
- **Error**: `CreateEnvironmentEc2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateEnvironmentEc2OrStr` | `amazon_cloud9/models/enums/x_amz_target_create_environment_ec2.py` |
| `CreateEnvironmentEc2ErrorBody` | `amazon_cloud9/errors/create_environment_ec2_error.py` |

### client.environments.delete_environment

- **Route**: `POST /#DeleteEnvironment`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment(x_amz_target: XAmzTargetAwsCloud9EnvironmentsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEnvironmentErrorBody]`
- **Error**: `DeleteEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCloud9EnvironmentsApiOrStr` | `amazon_cloud9/models/enums/x_amz_target_aws_cloud9_environments_api.py` |
| `DeleteEnvironmentErrorBody` | `amazon_cloud9/errors/delete_environment_error.py` |

### client.environments.describe_environments

- **Route**: `POST /#DescribeEnvironments`
- **Auth**: `sigv4`
- **Signature**: `def describe_environments(x_amz_target: XAmzTargetDescribeEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEnvironmentsErrorBody]`
- **Error**: `DescribeEnvironmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEnvironmentsOrStr` | `amazon_cloud9/models/enums/x_amz_target_describe_environments.py` |
| `DescribeEnvironmentsErrorBody` | `amazon_cloud9/errors/describe_environments_error.py` |

### client.environments.list_environments

- **Route**: `POST /#ListEnvironments`
- **Auth**: `sigv4`
- **Signature**: `def list_environments(x_amz_target: XAmzTargetListEnvironmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEnvironmentsErrorBody]`
- **Error**: `ListEnvironmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEnvironmentsOrStr` | `amazon_cloud9/models/enums/x_amz_target_list_environments.py` |
| `ListEnvironmentsErrorBody` | `amazon_cloud9/errors/list_environments_error.py` |

### client.environments.update_environment

- **Route**: `POST /#UpdateEnvironment`
- **Auth**: `sigv4`
- **Signature**: `def update_environment(x_amz_target: XAmzTargetUpdateEnvironmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEnvironmentErrorBody]`
- **Error**: `UpdateEnvironmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEnvironmentOrStr` | `amazon_cloud9/models/enums/x_amz_target_update_environment.py` |
| `UpdateEnvironmentErrorBody` | `amazon_cloud9/errors/update_environment_error.py` |

