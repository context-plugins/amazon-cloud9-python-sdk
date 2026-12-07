<!-- Generated file — do not edit; regenerated with the SDK. -->

# EnvironmentMembership — operations

Accessor: `client.environment_membership` · Source: `amazon_cloud9/apis/environment_membership.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.environment_membership.create_environment_membership

- **Route**: `POST /#CreateEnvironmentMembership`
- **Auth**: `sigv4`
- **Signature**: `def create_environment_membership(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEnvironmentMembershipErrorBody]`
- **Error**: `CreateEnvironmentMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_cloud9/models/enums/x_amz_target.py` |
| `CreateEnvironmentMembershipErrorBody` | `amazon_cloud9/errors/create_environment_membership_error.py` |

### client.environment_membership.delete_environment_membership

- **Route**: `POST /#DeleteEnvironmentMembership`
- **Auth**: `sigv4`
- **Signature**: `def delete_environment_membership(x_amz_target: XAmzTargetDeleteEnvironmentMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEnvironmentMembershipErrorBody]`
- **Error**: `DeleteEnvironmentMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEnvironmentMembershipOrStr` | `amazon_cloud9/models/enums/x_amz_target_delete_environment_membership.py` |
| `DeleteEnvironmentMembershipErrorBody` | `amazon_cloud9/errors/delete_environment_membership_error.py` |

### client.environment_membership.describe_environment_memberships

- **Route**: `POST /#DescribeEnvironmentMemberships`
- **Auth**: `sigv4`
- **Signature**: `def describe_environment_memberships(x_amz_target: XAmzTargetDescribeEnvironmentMembershipsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEnvironmentMembershipsErrorBody]`
- **Error**: `DescribeEnvironmentMembershipsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeEnvironmentMembershipsOrStr` | `amazon_cloud9/models/enums/x_amz_target_describe_environment_memberships.py` |
| `DescribeEnvironmentMembershipsErrorBody` | `amazon_cloud9/errors/describe_environment_memberships_error.py` |

### client.environment_membership.update_environment_membership

- **Route**: `POST /#UpdateEnvironmentMembership`
- **Auth**: `sigv4`
- **Signature**: `def update_environment_membership(x_amz_target: XAmzTargetUpdateEnvironmentMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEnvironmentMembershipErrorBody]`
- **Error**: `UpdateEnvironmentMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEnvironmentMembershipOrStr` | `amazon_cloud9/models/enums/x_amz_target_update_environment_membership.py` |
| `UpdateEnvironmentMembershipErrorBody` | `amazon_cloud9/errors/update_environment_membership_error.py` |

