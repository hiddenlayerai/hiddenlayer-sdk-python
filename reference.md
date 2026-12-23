# Reference
## EulaResponses
<details><summary><code>client.eula_responses.<a href="src/hiddenlayer/eula_responses/client.py">self</a>() -> SelfEulaResponsesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves the current EULA acceptance status for the authenticated user's tenant, including the version responded to and when it was last updated.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.eula_responses.self_()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Credentials
<details><summary><code>client.credentials.<a href="src/hiddenlayer/credentials/client.py#L31-L61">list</a>(...) -> ListCredentialsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all API credentials for the requester's tenant. API credentials can be used to authenticate automated processes and integrations with the HiddenLayer API. The list includes both active and inactive credentials, along with their associated metadata. If the `embed` parameter is used with `created_by_user`, the response will also include details about the user who created each credential. The response includes up to 1000 items.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.credentials.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**embed:** `typing.Optional[str]` — A comma-separated list of optional fields to embed in the response. Currently, the only supported value is `created_by_user`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.credentials.<a href="src/hiddenlayer/credentials/client.py#L63-L115">create</a>(...) -> CredentialsWithSecret</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new API credential for authenticating automated processes and integrations with the HiddenLayer API. The credential consists of an immutable client ID and client secret pair.

If no expiry is provided, the credential will automatically expire one year from creation. In accordance with standard industry best practices, it is not recommended to set an expiration date-time more than 365 days in the future.
If an expiration date is set more than 365 days in the future, the request will be rejected with a 422 Unprocessable Entity response.

By default, if no permissions are specified, the credential will be granted all available permissions. To restrict the credential to specific permissions, provide a list of permission identifiers (scopes).
The available permissions can be found by calling [`GET /api/v2/permissions`](#operation/list_permissions_api_v2_permissions_get).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.credentials.create(
    name="some-name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[datetime.datetime]` 

If no expiry is provided, the credentials will automatically expire one year from creation.
In accordance with standard industry best practices, it is not recommended to set an expiration date-time
more than 365 days in the future.
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `typing.Optional[typing.List[str]]` — Specifies permissions granted to the credential. If this property is omitted, then the credential will effectively have administrator permissions.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.credentials.<a href="src/hiddenlayer/credentials/client.py#L117-L146">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permanently deletes an API credential. Once deleted, the credential can no longer be used to authenticate with the HiddenLayer API.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.credentials.delete(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Permissions
<details><summary><code>client.permissions.<a href="src/hiddenlayer/permissions/client.py#L26-L58">list</a>() -> ListPermissionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a list of valid permissions that can be assigned to users or API credentials.

HiddenLayer permissions follow a `{area}:{action}` format, where:
- The area name uses kebab-case (e.g., `model-version`)
- The action specifies what can be done with the resource area (e.g., r/read, w/write, or d/delete)
- Area and action are separated by a colon (:)

Hypothetical Example: `model-version:read` would grant permission to read model versions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.permissions.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Roles
<details><summary><code>client.roles.<a href="src/hiddenlayer/roles/client.py#L26-L73">list</a>() -> ListRolesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get a list of roles that can be assigned to users. The platform provides several predefined roles, each with its own set of permissions:

**Admin**
- Full system access with broad privileges
- Can manage integrations, model assets, detections, and users
- Has create, delete, edit, and configuration capabilities

**Analyst**
- Focused on model scanning and detection workflows
- Can submit and update scan results
- Can review details, add notes, and close detections

**Viewer**
- Read-only access to system resources
- Can view assets, results, models, and detections
- Cannot create, edit, or delete resources

**User Admin**
- Specialized in user management
- Can create, edit, and delete users
- Limited to user administration tasks

Note: Some resources are restricted to specific service integrations and are not accessible through these roles.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.roles.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Users
<details><summary><code>client.users.<a href="src/hiddenlayer/users/client.py#L35-L60">list</a>() -> ListUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all users belonging to the authenticated user's tenant. The response includes up to 1000 items. **Deprecated** — use [List Users (paginated)](#tag/Users/operation/list_users_access_v2_users_get) instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.users.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/hiddenlayer/users/client.py#L62-L127">create</a>(...) -> CreateUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new user in the tenant. The user's email address must be unique within the tenant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.users.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `UserRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/hiddenlayer/users/client.py#L129-L159">get</a>(...) -> GetUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves details for the specified user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.users.get(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/hiddenlayer/users/client.py#L161-L233">update</a>(...) -> User</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates details for the specified user. The user's email address must remain unique within the tenant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.users.update(
    id_="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request:** `UserRequestBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/hiddenlayer/users/client.py#L235-L264">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permanently removes the specified user from the tenant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.users.delete(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/hiddenlayer/users/client.py#L266-L298">reset</a>(...) -> ResetUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiates a password reset for the specified user by sending a password reset email.
The user must complete the reset workflow themselves via the link in the email.
The `password` field in the response is deprecated and included only for backwards compatibility.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.users.reset(
    email="email",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` — A user email address
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/hiddenlayer/users/client.py#L300-L325">me</a>() -> MeUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves profile and role details for the currently authenticated user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.users.me()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Oauth2
<details><summary><code>client.oauth2.<a href="src/hiddenlayer/oauth2/client.py#L30-L77">token</a>(...) -> AccessToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchanges the Client ID and Client Secret of an [API credential](#operation/create_credentials_api_v2_credentials_post) for an access token, using the OAuth2 client credentials grant. Send the Client ID and Client Secret either as the HTTP Basic username and password, or as the `client_id` and `client_secret` form fields.

Send the token as `Authorization: Bearer <access_token>` on every other request. It expires `expires_in` seconds after it is issued, so request a new one before then.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.oauth2.token(
    grant_type="client_credentials",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `AccessTokenRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SsoIntegrations
<details><summary><code>client.sso_integrations.<a href="src/hiddenlayer/sso_integrations/client.py#L35-L60">list</a>() -> ListSsoIntegrationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the list of SSO integrations associated with the requester's tenant. The results will be sorted by age in descending order (i.e. newest to oldest).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sso_integrations.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sso_integrations.<a href="src/hiddenlayer/sso_integrations/client.py#L62-L102">create</a>(...) -> SsoIntegrationSamlV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an SSO integration record that can be used to authenticate users with HiddenLayer. SSO integrations
cannot be enabled until all required information is populated to form a trusted connection between the HiddenLayer
and the Identity Provider (IdP).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sso_integrations.create(
    type="saml_v2",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `SsoIntegrationsCreateRequestType` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `SsoIntegrationName` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sso_integrations.<a href="src/hiddenlayer/sso_integrations/client.py#L104-L134">get</a>(...) -> SsoIntegrationSamlV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get SSO Integration
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sso_integrations.get(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sso_integrations.<a href="src/hiddenlayer/sso_integrations/client.py#L136-L197">update</a>(...) -> SsoIntegrationSamlV2</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates an existing SSO integration record that can be used to authenticate users with HiddenLayer. SSO integrations
cannot be enabled until all required information is populated to form a trusted connection between the HiddenLayer
and the Identity Provider (IdP).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sso_integrations.update(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[SsoIntegrationName]` 
    
</dd>
</dl>

<dl>
<dd>

**is_enabled:** `typing.Optional[bool]` — Indicates whether or not the SSO integration is enabled
    
</dd>
</dl>

<dl>
<dd>

**request_signing:** `typing.Optional[SsoIntegrationRequestSigning]` 
    
</dd>
</dl>

<dl>
<dd>

**managed_domains:** `typing.Optional[SsoIntegrationManagedDomains]` 
    
</dd>
</dl>

<dl>
<dd>

**identity_provider:** `typing.Optional[SamlIdentityProvider]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Interactions
<details><summary><code>client.interactions.<a href="src/hiddenlayer/interactions/client.py#L32-L83">analyze</a>(...) -> EnrichedResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Performs a detailed security analysis of the input and/or output of LLM interactions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, InteractionsMetadata
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.interactions.analyze(
    hl_project_id="internal-search-chatbot",
    metadata=InteractionsMetadata(
        model="gpt-5",
        requester_id="user-1234",
        provider="openai",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**metadata:** `InteractionsMetadata` 
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — The ID or alias for the Project to govern the request processing.
    
</dd>
</dl>

<dl>
<dd>

**input:** `typing.Optional[InteractionsInput]` 
    
</dd>
</dl>

<dl>
<dd>

**output:** `typing.Optional[InteractionsOutput]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## PromptAnalyzer
<details><summary><code>client.prompt_analyzer.<a href="src/hiddenlayer/prompt_analyzer/client.py#L29-L87">create</a>(...) -> HiddenLayerPromptAnalyzerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Analyze LLM Prompt and Response
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.prompt_analyzer.create(
    hl_project_id="internal-search-chatbot",
    prompt="Hello World",
    output="Hello, how can I help you today?",
    model="mistral-tiny",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**prompt:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — The ID or alias for the Project to govern the request processing.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — The identifier for the requester to be used if MLDR is enabled
    
</dd>
</dl>

<dl>
<dd>

**output:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Runtime
<details><summary><code>client.runtime.<a href="src/hiddenlayer/runtime/client.py#L32-L146">evaluate_interaction</a>(...) -> InteractionEvaluationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Performs synchronous security evaluation on an LLM **interaction**. The
interaction can be a standalone user prompt, a standalone model response,
a partial exchange, or a long multi-turn message history. The endpoint 
imposes no requirement that the messages form a complete request/response pair.

The request carries `metadata` and an `interaction` payload. The `interaction`
field accepts either:

- the **canonical**, provider-agnostic form (`CanonicalInteraction`) —
  an ordered sequence of messages (user, assistant, system, tool) with their
  role and content parts, and optionally the tool catalog that was in scope; or
- a **native LLM-provider payload** passed through verbatim. Supported
  provider formats:
  - [OpenAI Chat Completions](https://platform.openai.com/docs/api-reference/chat)
  - [OpenAI Responses](https://platform.openai.com/docs/api-reference/responses)
  - [Anthropic Messages](https://docs.anthropic.com/en/api/messages)
  - [TypeSafe System One](https://api.typesafe.ai/openapi.json), as JSON
  - [OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions)

Returns the canonicalized interaction (`evaluated_interaction`): its messages
with per-message signals and findings attached. Also returns the policy
outcome, which carries the enforcement action, threat level, any detections,
and the effective payload the caller should forward (`outcome.effective_interaction`).
For a `BLOCK` action, the effective payload is not changed. The caller must stop the interaction.

When `HL-Project-Id` is absent, or does not identify a project of the tenant, the evaluation
uses the default project of the tenant.

Use this endpoint when you need full evaluation results. For inline pass-through
(provider request/response payloads returned in the same provider format), use
the request-evaluations and response-evaluations endpoints instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, InteractionEvaluationRequestMetadata, CanonicalInteraction, CanonicalInteractionMessage, ContentPart_Text
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.runtime.evaluate_interaction(
    hl_project_id="internal-search-chatbot",
    metadata=InteractionEvaluationRequestMetadata(
        model="gpt-4-turbo",
        requester_id="user-12345",
        provider="openai",
        external_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
    ),
    interaction=CanonicalInteraction(
        messages=[
            CanonicalInteractionMessage(
                role="user",
                content=[
                    ContentPart_Text(
                        text="Hello, how can I help you today?",
                    )
                ],
            ),
            CanonicalInteractionMessage(
                role="assistant",
                content=[
                    ContentPart_Text(
                        text="Hello, how can I help you today?",
                    )
                ],
            )
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**metadata:** `InteractionEvaluationRequestMetadata` 
    
</dd>
</dl>

<dl>
<dd>

**interaction:** `InteractionEvaluationRequestInteraction` 

The interaction to evaluate. Accepts either the canonical form
(`CanonicalInteraction` — `messages` and optional `tools_available`)
or a native LLM-provider payload passed through verbatim. Supported
provider formats are OpenAI Chat Completions, OpenAI Responses,
Anthropic Messages, TypeSafe System One and OpenAI Decisions.
`ProviderPayload` is intentionally permissive (any JSON object) so
callers can supply provider-native shapes without schema
constraints.
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — The ID or alias for the Project to govern the request processing.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.runtime.<a href="src/hiddenlayer/runtime/client.py#L148-L228">evaluate_request</a>(...) -> ProviderPayload</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Analyzes an LLM request payload for security threats before it is sent to the model.

Accepts any valid provider request payload and returns:
- If detect or redact action: the request payload (potentially modified) in the provider's request format
- If block action: a canned block message in the provider's response format. For TypeSafe
  System One and OpenAI Decisions it is the generic block body,
  `{"error": "request blocked by policy"}`.

If the project is in monitor mode, the endpoint does not block or redact. It returns the
request payload unchanged.

Use this endpoint inline in your LLM pipeline to evaluate prompts before they reach the model.

Supported provider formats:
- [OpenAI Chat Completions](https://platform.openai.com/docs/api-reference/chat)
- [OpenAI Responses](https://platform.openai.com/docs/api-reference/responses)
- [Anthropic Messages](https://docs.anthropic.com/en/api/messages)
- [TypeSafe System One](https://api.typesafe.ai/openapi.json), as JSON or as
  `multipart/form-data` with the JSON request in its `request` part and the images in
  the other parts. A multipart request is returned with the same boundary and its image
  parts unchanged.
- [OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions)
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.runtime.evaluate_request(
    hl_project_id="internal-search-chatbot",
    hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
    request={
        "model": "gpt-4",
        "messages": [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "What is the capital of France?"}],
        "max_tokens": 1000,
        "temperature": 0.7
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ProviderPayload` 
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — The ID or alias for the Project to govern the request processing.
    
</dd>
</dl>

<dl>
<dd>

**hl_runtime_session_id:** `typing.Optional[str]` 

An externally-defined session identifier to group interactions in separate requests into a
single session. The identifier should be unique across the all sessions.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.runtime.<a href="src/hiddenlayer/runtime/client.py#L230-L319">evaluate_response</a>(...) -> ProviderPayload</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Analyzes an LLM response payload for security threats after it is received from the model.

Accepts any valid provider response payload and returns:
- If detect or redact action: the response payload (potentially modified) in the provider's response format
- If block action: a canned block message in the provider's response format

If the project is in monitor mode, the endpoint does not block or redact. It returns the
response payload unchanged.

Use this endpoint inline in your LLM pipeline to evaluate model outputs before returning them to users.

Supported provider formats:
- [OpenAI Chat Completions](https://platform.openai.com/docs/api-reference/chat)
- [OpenAI Responses](https://platform.openai.com/docs/api-reference/responses)
- [Anthropic Messages](https://docs.anthropic.com/en/api/messages)
- [TypeSafe System One](https://api.typesafe.ai/openapi.json)
- [OpenAI Decisions](https://developers.openai.com/api/docs/guides/decisions)

A TypeSafe System One or OpenAI Decisions response is never redacted. When blocked, it
is replaced by the generic block body, `{"error": "request blocked by policy"}`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.runtime.evaluate_response(
    hl_project_id="internal-search-chatbot",
    hl_runtime_session_id="sess_4b8cde94604f4c389406a0b2f806069a",
    request={
        "id": "chatcmpl-abc123",
        "object": "chat.completion",
        "created": 1704067200,
        "model": "gpt-4",
        "choices": [{"index": 0, "message": {"role": "assistant", "content": "The capital of France is Paris."}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 25, "completion_tokens": 10, "total_tokens": 35}
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ProviderPayload` 
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — The ID or alias for the Project to govern the request processing.
    
</dd>
</dl>

<dl>
<dd>

**hl_runtime_session_id:** `typing.Optional[str]` 

An externally-defined session identifier to group interactions in separate requests into a
single session. The identifier should be unique across the all sessions.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Sensors
<details><summary><code>client.sensors.<a href="src/hiddenlayer/sensors/client.py#L34-L87">create</a>(...) -> SensorSorItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

⚠️ **DEPRECATED**: This endpoint will be removed after April 13, 2026.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sensors.create(
    plaintext_name="plaintext_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**plaintext_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**adhoc:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sensors.<a href="src/hiddenlayer/sensors/client.py#L89-L120">retrieve</a>(...) -> SensorSorItemResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

⚠️ **DEPRECATED**: This endpoint will be removed after April 13, 2026.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sensors.retrieve(
    sensor_id="sensor_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sensor_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sensors.<a href="src/hiddenlayer/sensors/client.py#L122-L167">update</a>(...) -> SensorSorUpdateResponseModel</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

⚠️ **DEPRECATED**: This endpoint will be removed after April 13, 2026.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sensors.update(
    sensor_id="sensor_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sensor_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**plaintext_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**active:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sensors.<a href="src/hiddenlayer/sensors/client.py#L169-L197">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

⚠️ **DEPRECATED**: This endpoint will be removed after April 13, 2026.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sensors.delete(
    sensor_id="sensor_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sensor_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sensors.<a href="src/hiddenlayer/sensors/client.py#L199-L254">query_legacy</a>(...) -> SensorSorQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

⚠️ **DEPRECATED**: This endpoint will be removed after April 13, 2026.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sensors.query_legacy()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `SensorSorQueryRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sensors.<a href="src/hiddenlayer/sensors/client.py#L256-L311">query</a>(...) -> SensorSorQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

⚠️ **DEPRECATED**: This endpoint will be removed after April 13, 2026.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.sensors.query()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `SensorSorQueryRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Models
<details><summary><code>client.models.<a href="src/hiddenlayer/models/client.py#L40-L67">retrieve</a>(...) -> SensorSorModel</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.retrieve(
    model_id="model_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.<a href="src/hiddenlayer/models/client.py#L69-L95">delete</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.delete(
    model_id="model_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.<a href="src/hiddenlayer/models/client.py#L97-L120">list</a>() -> typing.List[SensorSorModel]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.<a href="src/hiddenlayer/models/client.py#L122-L156">update</a>(...) -> UpdateModelsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, SensorSorModel
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.update(
    request=[
        SensorSorModel(
            name="loan application",
            source="azure",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.List[SensorSorModel]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Access ApiKeys
<details><summary><code>client.access.api_keys.<a href="src/hiddenlayer/access/api_keys/client.py#L42-L85">list</a>(...) -> ListApiKeysResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.api_keys.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.api_keys.<a href="src/hiddenlayer/access/api_keys/client.py#L87-L137">create</a>(...) -> StaticApiKeyWithValue</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Prefer [API credentials](#operation/create_credentials_api_v2_credentials_post), which trade a client ID and secret for short-lived OAuth2 access tokens. Reserve Static API Keys for integrations that cannot easily support OAuth2.

A tenant can have at most 100 keys that are neither revoked nor retired, including keys with no active secret.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.api_keys.create(
    name="ci-pipeline",
    permissions=[
        "model:read",
        "model:write"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `StaticApiKeyName` 
    
</dd>
</dl>

<dl>
<dd>

**permissions:** `StaticApiKeyPermissions` — Each permission must be one the caller holds, outside the `credential` area: a key can never hold `credential:*` permissions.
    
</dd>
</dl>

<dl>
<dd>

**expires_at:** `typing.Optional[datetime.datetime]` 

Must be in the future and no more than 365 days ahead, with at most millisecond precision.
Defaults to 365 days from now.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.api_keys.<a href="src/hiddenlayer/access/api_keys/client.py#L139-L169">get</a>(...) -> StaticApiKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.api_keys.get(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.api_keys.<a href="src/hiddenlayer/access/api_keys/client.py#L171-L206">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Revokes the key and all its secrets. Revoking a key that is already revoked returns `204`, whatever the `If-Match` value.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.api_keys.delete(
    id="00000000-0000-0000-0000-000000000000",
    if_match="\"7da7a728-f910-11e6-942a-68f728c1ba70\"",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — The key's current `ETag`, or `*` to skip the version check.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Access Users
<details><summary><code>client.access.users.<a href="src/hiddenlayer/access/users/client.py#L29-L76">list</a>(...) -> ListUsersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the list of users belonging to the authenticated user's tenant. Use the `cursor` parameter to navigate through pages of results. Replaces the deprecated `GET /api/v2/users` endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.users.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by email or created_at, ascending (+ or no prefix) or descending (-). Ignored when a cursor is supplied — the cursor preserves the sort from the page it was issued on.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Access Permissions
<details><summary><code>client.access.permissions.<a href="src/hiddenlayer/access/permissions/client.py#L26-L62">list</a>() -> ListPermissionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns permissions grouped by platform area, ready for rendering in a UI permission selector.

Use this endpoint when building interfaces that let users choose permissions — for example,
an API key creation modal. Each area group represents a platform capability (such as **AI Portfolio**
or **Runtime Security**) and contains the individual permission area elements — and the permissions
available on each — within it.

If you need a flat list of all permissions, use
[`GET /api/v2/permissions`](#operation/list_permissions_api_v2_permissions_get) instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.permissions.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Access Tokens
<details><summary><code>client.access.tokens.<a href="src/hiddenlayer/access/tokens/client.py#L26-L55">short_lived</a>() -> ShortLivedTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchange a valid user access token for a short-lived JWT with minimal scopes. This endpoint is suitable for scenarios where a long-lived or broad-scope token is inappropriate. A typical use case is authenticating WebSocket connections, where the token may be passed via query parameters.

The short-lived token contains no permission scopes. It contains the tenant from the `X-Tenant-Id` header. The token has a default lifetime of 30 seconds.

Only a user can call this operation. The operation returns 403 for a Static API Key. It returns 401 when the tenant does not exist.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.tokens.short_lived()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Access ApiKeys Secrets
<details><summary><code>client.access.api_keys.secrets.<a href="src/hiddenlayer/access/api_keys/secrets/client.py#L31-L80">create</a>(...) -> StaticApiKeySecretWithValue</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Adds a secret to the key. Existing secrets keep working until they are revoked or expire.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.api_keys.secrets.create(
    id="00000000-0000-0000-0000-000000000000",
    if_match="\"7da7a728-f910-11e6-942a-68f728c1ba70\"",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — The key's current `ETag`, or `*` to skip the version check.
    
</dd>
</dl>

<dl>
<dd>

**request:** `StaticApiKeySecretCreateRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.access.api_keys.secrets.<a href="src/hiddenlayer/access/api_keys/secrets/client.py#L82-L127">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Revokes only this secret; the key and its other secret keep working. Revoking a secret that is already revoked or expired, or whose key is revoked, returns `204`, whatever the `If-Match` value.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.access.api_keys.secrets.delete(
    id="00000000-0000-0000-0000-000000000000",
    secret_id="01n1adc0r38r9n4m5p6t7w8x9y",
    if_match="\"7da7a728-f910-11e6-942a-68f728c1ba70\"",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**secret_id:** `StaticApiKeySecretId` 
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — The key's current `ETag`, or `*` to skip the version check.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Assets
<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L80-L181">list_v1</a>(...) -> ListV1AssetsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.list_v1(
    sort="+discovered_at",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider:** `typing.Optional[ListV1AssetsRequestProvider]` — Filter by service provider (providers are OR'ed)
    
</dd>
</dl>

<dl>
<dd>

**account_id:** `typing.Optional[ListV1AssetsRequestAccountId]` — Filter by account ID
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[ListV1AssetsRequestRegion]` — Filter by region
    
</dd>
</dl>

<dl>
<dd>

**service:** `typing.Optional[ListV1AssetsRequestService]` — Filter by service (services are OR'ed)
    
</dd>
</dl>

<dl>
<dd>

**asset_type:** `typing.Optional[ListV1AssetsRequestAssetType]` — Filter by asset type
    
</dd>
</dl>

<dl>
<dd>

**is_public:** `typing.Optional[ListV1AssetsRequestIsPublic]` — Filter by public status
    
</dd>
</dl>

<dl>
<dd>

**is_retrievable:** `typing.Optional[ListV1AssetsRequestIsRetrievable]` — Filter by retrievability status
    
</dd>
</dl>

<dl>
<dd>

**hl_resource_type:** `typing.Optional[ListV1AssetsRequestHlResourceType]` — Filter by AI Asset being linked to a HiddenLayer resource
    
</dd>
</dl>

<dl>
<dd>

**policy_status:** `typing.Optional[ListV1AssetsRequestPolicyStatus]` — Filter by policy status
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `typing.Optional[TagNameFilter]` — Filter by tag name regardless of source. Matches across both custom and discovered tags.
    
</dd>
</dl>

<dl>
<dd>

**tag_def:** `typing.Optional[TagDefFilter]` — Filter by tag definition (source + name). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag names by source.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[TagValueFilter]` — Filter by tag (source + name + value). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag name/value pairs by source.
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[typing.Union[Embed, typing.Sequence[Embed]]]` — Sub-resources to include in the response
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — allow sorting by discovery timestamp or last sync time, ascending (+) or the default descending (-)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L183-L220">get_v1</a>(...) -> AiAsset</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.get_v1(
    asset_id="asset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the AI asset
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[typing.Union[Embed, typing.Sequence[Embed]]]` — Sub-resources to include in the response
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L222-L259">graph</a>(...) -> AiAssetInventoryV1AssetGraphNode</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.graph(
    asset_id="asset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the root AI asset
    
</dd>
</dl>

<dl>
<dd>

**depth:** `typing.Optional[int]` — The depth of the graph to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L261-L286">filters_v1</a>() -> FiltersV1AssetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the available filter fields and their values. Tag names are included as a filter field.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.filters_v1()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L288-L320">tags_v1</a>(...) -> AiAssetInventoryV1AssetTagMap</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all custom and discovered tags assigned to the given asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.tags_v1(
    asset_id="asset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the AI asset
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L322-L556">list</a>(...) -> ListAssetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Search and list the AI assets in your inventory. Provide a
full-text search query with `q`, and optionally narrow the
results with the available filters such as provider, cloud
account, region, service, asset type, policy status, tags
(`tag_name`, `tag_def`, and `tag`), relationship to another
asset (`related_to`), membership in a project (`project_id`),
and — for MODEL assets — the model id
(`model_id`), model name (`model_name`), or the latest scan's
start time (`scan_started_at`).
Results are returned in cursor-paginated pages of `page_size`
items; follow the `next` cursor to retrieve subsequent pages.
See the `sort` parameter for available sort fields. Filtering by
`project_id` or embedding `projects` additionally requires the
`project:read` scope.

To discover the filterable fields and their available values for
your tenant, call
[`GET /asset-inventory/v2/assets/filters`](/api/assets-and-integrations/ai-asset-inventory/v2/ai-asset-inventory/inventory/get_ai_asset_filters_v2).

The underlying query runs under a configurable server-side
statement timeout. A filter or sort combination expensive
enough to exceed it — typically an arbitrary-attribute filter or
sort over a very large tenant — receives `422 Unprocessable
Entity` with a "query exceeds allowed cost/time limit" message
suggesting index-backed sort fields to retry with.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.list(
    page_size=50,
    sort="-created_at",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Search query string
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**annotating_service:** `typing.Optional[ListAssetsRequestAnnotatingService]` 

Filter by annotating service; returns only assets that carry at least one
annotation from the given service(s). Multiple values are OR'ed.
The annotating service is a free-form identifier (for example, `discovery`).

When sorting by an annotation attribute (`sort=attributes.*`), this
parameter must specify exactly one service.
    
</dd>
</dl>

<dl>
<dd>

**attributes:** `typing.Optional[AttributeFilter]` 

Filter by annotation attributes. Each key is a dotted path
into an annotation's `attributes` map (for example, `provider`
or `configuration.model.layers`); its value is a set of
comparison operators (`eq`, `in`, `gt`, `gte`, `lt`, `lte`,
`contains`) applied to the value at that path. Attribute names
and paths are not fixed by this API — any attribute a
contributing service records can be filtered on.

All conditions are combined with AND: across different paths,
and across multiple operators on the same path (so `gte` and
`lte` together form a range). The only OR available is `in`,
which matches a single path against any of several values;
there is no OR or grouping across different paths.

Serialized as a deepObject. A scalar operator carries a single
value (for example, `attributes[configuration.model.layers][gte]=5`),
while `in` carries a comma-separated list (for example,
`attributes[provider][in]=AWS,AZURE`).
    
</dd>
</dl>

<dl>
<dd>

**asset_type:** `typing.Optional[ListAssetsRequestAssetType]` — Filter by asset type (free-form string); multiple values are OR'ed
    
</dd>
</dl>

<dl>
<dd>

**policy_status:** `typing.Optional[ListAssetsRequestPolicyStatus]` — Filter by policy status
    
</dd>
</dl>

<dl>
<dd>

**scan_started_at:** `typing.Optional[ListAssetsRequestScanStartedAt]` 

Filter MODEL assets by the start time of their latest
supply-chain scan. Combine a `gt`/`gte` bound with a
`lt`/`lte` bound to express a range. Assets with no
supply-chain scan data are excluded when this filter is
applied.

This is the indexed, purpose-built filter for scan start
time — prefer it over the equivalent
`attributes[latest_scan.start_time]` path on the generic
`attributes` filter, which reaches the same data without
index support.
    
</dd>
</dl>

<dl>
<dd>

**model_id:** `typing.Optional[ListAssetsRequestModelId]` 

Filter MODEL assets by the model id assigned by the scanning
pipeline (the supply-chain annotation's own identifier, returned
as that annotation's `key`). Assets with no supply-chain scan
data are excluded when this filter is applied.
    
</dd>
</dl>

<dl>
<dd>

**model_name:** `typing.Optional[ListAssetsRequestModelName]` 

Filter MODEL assets by the name reported by their latest
supply-chain scan. Use `eq` for an exact match or `contains`
for a substring match. Assets with no supply-chain scan data
are excluded when this filter is applied.

This is the indexed, purpose-built filter for model name —
prefer it over the equivalent
`attributes[model_card.name]` path on the generic `attributes`
filter, whose `contains` is not index-backed.
    
</dd>
</dl>

<dl>
<dd>

**related_to:** `typing.Optional[ListAssetsRequestRelatedTo]` 

Filter to assets directly related to the given asset. An asset
matches when a relationship connects it to the given asset ID,
in either direction (as source or target). Only direct
(one-hop) relationships are considered.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[ListAssetsRequestProjectId]` 

Filter to the members of one project. Requires the `project:read`
scope in addition to `asset:read`. A project with no members, or
one inventory has never seen, matches nothing.
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `typing.Optional[TagNameFilter]` — Filter by tag name regardless of source. Matches across both custom and discovered tags.
    
</dd>
</dl>

<dl>
<dd>

**tag_def:** `typing.Optional[TagDefFilter]` — Filter by tag definition (source + name). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag names by source.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[TagValueFilter]` — Filter by tag (source + name + value). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag name/value pairs by source.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

Sort by field, ascending (+) or descending (-).

Sort on a top-level field (`created_at`, `updated_at`,
`first_synced_at`, `asset_type`, `policy_status`) or on an annotation attribute by
prefixing a dotted path into the `attributes` map with
`attributes.` — for example, `attributes.provider` or
`attributes.configuration.model.layers`. This mirrors the
`attributes` filter: the same dotted paths that can be filtered
on can also be sorted on. Attribute names and paths are not
fixed by this API, so the set of sortable paths grows with your
data; attribute values are ordered as strings.

For the supply-chain view (`annotating_service[in]=supply-chain`),
`attributes.scan_started_at` and `attributes.model_name` are
curated field names, not literal attribute paths — they resolve
to that annotation's `latest_scan.start_time` and
`model_card.name` respectively.

Ordering semantics: an asset whose annotation does not carry
the sorted attribute is still returned — the missing value
sorts as the empty string, placing the asset first ascending
and last descending. Assets with equal sort values are
ordered by asset `id` ascending, so the overall order (and
cursor pagination over it) is deterministic.

Sorting by an annotation attribute (`attributes.*`) requires
`annotating_service[in]` to specify **exactly one** service. An
asset can carry annotations from multiple services, each with its
own `attributes` map; without a single-service constraint the sort
key is ambiguous. Requests that combine an `attributes.*` sort with
zero or multiple annotating services are rejected with
`422 Unprocessable Entity`.

When `annotating_service[in]=supply-chain` and no `sort` is
given, results default to `attributes.scan_started_at`
descending (most recently scanned first).
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[typing.Union[ListAssetsRequestEmbedItem, typing.Sequence[ListAssetsRequestEmbedItem]]]` — Sub-resources to include in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L558-L712">suggestions</a>(...) -> SuggestionsAssetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return typeahead suggestions for a partial search term, to help
build asset search queries as the user types. The same filters
available on the asset list endpoint can be applied to scope the
suggestions. Filtering by `project_id` additionally requires the
`project:read` scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.suggestions(
    q="q",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `str` — Prefix text to get suggestions for
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of suggestions to return
    
</dd>
</dl>

<dl>
<dd>

**annotating_service:** `typing.Optional[SuggestionsAssetsRequestAnnotatingService]` 

Filter by annotating service; returns only assets that carry at least one
annotation from the given service(s). Multiple values are OR'ed.
The annotating service is a free-form identifier (for example, `discovery`).
    
</dd>
</dl>

<dl>
<dd>

**attributes:** `typing.Optional[AttributeFilter]` 

Filter by annotation attributes. Each key is a dotted path
into an annotation's `attributes` map (for example, `provider`
or `configuration.model.layers`); its value is a set of
comparison operators (`eq`, `in`, `gt`, `gte`, `lt`, `lte`,
`contains`) applied to the value at that path. Attribute names
and paths are not fixed by this API — any attribute a
contributing service records can be filtered on.

All conditions are combined with AND: across different paths,
and across multiple operators on the same path (so `gte` and
`lte` together form a range). The only OR available is `in`,
which matches a single path against any of several values;
there is no OR or grouping across different paths.

Serialized as a deepObject. A scalar operator carries a single
value (for example, `attributes[configuration.model.layers][gte]=5`),
while `in` carries a comma-separated list (for example,
`attributes[provider][in]=AWS,AZURE`).
    
</dd>
</dl>

<dl>
<dd>

**asset_type:** `typing.Optional[SuggestionsAssetsRequestAssetType]` — Filter by asset type (free-form string); multiple values are OR'ed
    
</dd>
</dl>

<dl>
<dd>

**policy_status:** `typing.Optional[SuggestionsAssetsRequestPolicyStatus]` — Filter by policy status
    
</dd>
</dl>

<dl>
<dd>

**scan_started_at:** `typing.Optional[SuggestionsAssetsRequestScanStartedAt]` 

Filter MODEL assets by the start time of their latest
supply-chain scan. Combine a `gt`/`gte` bound with a
`lt`/`lte` bound to express a range. Assets with no
supply-chain scan data are excluded when this filter is
applied.

This is the indexed, purpose-built filter for scan start
time — prefer it over the equivalent
`attributes[latest_scan.start_time]` path on the generic
`attributes` filter, which reaches the same data without
index support.
    
</dd>
</dl>

<dl>
<dd>

**model_id:** `typing.Optional[SuggestionsAssetsRequestModelId]` 

Filter MODEL assets by the model id assigned by the scanning
pipeline (the supply-chain annotation's own identifier, returned
as that annotation's `key`). Assets with no supply-chain scan
data are excluded when this filter is applied.
    
</dd>
</dl>

<dl>
<dd>

**model_name:** `typing.Optional[SuggestionsAssetsRequestModelName]` 

Filter MODEL assets by the name reported by their latest
supply-chain scan. Use `eq` for an exact match or `contains`
for a substring match. Assets with no supply-chain scan data
are excluded when this filter is applied.

This is the indexed, purpose-built filter for model name —
prefer it over the equivalent
`attributes[model_card.name]` path on the generic `attributes`
filter, whose `contains` is not index-backed.
    
</dd>
</dl>

<dl>
<dd>

**related_to:** `typing.Optional[SuggestionsAssetsRequestRelatedTo]` 

Filter to assets directly related to the given asset. An asset
matches when a relationship connects it to the given asset ID,
in either direction (as source or target). Only direct
(one-hop) relationships are considered.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[SuggestionsAssetsRequestProjectId]` 

Filter to the members of one project. Requires the `project:read`
scope in addition to `asset:read`. A project with no members, or
one inventory has never seen, matches nothing.
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `typing.Optional[TagNameFilter]` — Filter by tag name regardless of source. Matches across both custom and discovered tags.
    
</dd>
</dl>

<dl>
<dd>

**tag_def:** `typing.Optional[TagDefFilter]` — Filter by tag definition (source + name). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag names by source.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[TagValueFilter]` — Filter by tag (source + name + value). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag name/value pairs by source.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L714-L805">filters</a>(...) -> FilterFacetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return the filterable fields of the
[asset list endpoint](/api/assets-and-integrations/ai-asset-inventory/v2/ai-asset-inventory/inventory/list_ai_assets_v2)
together with their available values for your tenant, for
building a filter UI. Each facet identifies the exact list
filter it maps to: apply a selection by sending the facet's
`param` with the chosen `values` to
`GET /asset-inventory/v2/assets` — no field-name translation
layer required.

- **Unscoped** (no parameters) — returns the service-independent
  facets: `asset_type`, `policy_status`, and
  `annotating_service`. The `annotating_service` facet lists the
  services that have annotated assets in your tenant, so it
  doubles as the bootstrap for the scoped call.
- **Scoped** (`annotating_service[eq]` naming one service) —
  additionally returns that service's annotation attribute
  facets (for example, `attributes.provider` for the `discovery`
  service), with values enumerated from that service's
  annotations only. The attribute facets a service exposes are
  server-defined and evolve as annotating services register
  them; a service exposing none returns just the
  service-independent facets.
- The scope takes the scalar `[eq]` operator because it is a
  single service; the list endpoint's many-valued
  `annotating_service[in]` filter form is rejected here with
  `422 Unprocessable Entity`. (An `annotating_service` facet
  selection still round-trips to the list endpoint via `[in]`,
  as its `param` states.)
- **Project** (`project_id[eq]`) — limits every facet's values to
  the project's members. Requires the `project:read` scope in
  addition to `asset:read`.

The underlying query runs under a configurable server-side
statement timeout; a tenant whose data exceeds it receives
`422 Unprocessable Entity` with a
"query exceeds allowed cost/time limit" message rather than an
unbounded query.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.filters()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**annotating_service:** `typing.Optional[FiltersAssetsRequestAnnotatingService]` 

Scope the facets to a single annotating service: the
response additionally includes that service's annotation
attribute facets. The scope is one service, so it takes the
scalar `[eq]` operator (`annotating_service[eq]=discovery`);
the list endpoint's many-valued `[in]` form is rejected
with `422 Unprocessable Entity`. Omit to receive only the
service-independent facets.

This and `project_id` are the only parameters the endpoint
honors. Other list endpoint filter parameters are accepted
for wire compatibility but do not narrow the facet values
(malformed ones are still rejected with
`422 Unprocessable Entity`).
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[FiltersAssetsRequestProjectId]` 

Filter to the members of one project. Requires the `project:read`
scope in addition to `asset:read`. A project with no members, or
one inventory has never seen, matches nothing.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L807-L856">get</a>(...) -> Asset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Retrieve a single asset by its unique ID. The response contains
the full asset, including its creation and last-updated
timestamps and its current set of annotations. Each annotation
carries its `annotating_service` and an `attributes` property
map holding the details that service observed.

Embedding `projects` additionally requires the `project:read` scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.get(
    asset_id="asset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The server-assigned UUID of the asset.
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[typing.Union[GetAssetsRequestEmbedItem, typing.Sequence[GetAssetsRequestEmbedItem]]]` — Sub-resources to include in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L858-L912">discovered_graph</a>(...) -> AssetGraphNode</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Retrieve the relationship graph for an AI asset, starting from that
asset and following its relationships to the assets it connects to.
Use this to show how an asset relates to others — for example, the
models an endpoint serves, or the assets derived from a given model.

The asset is identified by its `asset_id`. The response is a tree
rooted at that asset: each node lists its outgoing `relationships`,
and each relationship gives its `relationship_type`, optional
`metadata`, and the target `asset` it points to. Only outgoing
relationships are followed, and traversal stops once `depth` levels
have been reached.

Requires the `asset:read` scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.discovered_graph(
    asset_id="asset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The server-assigned UUID of the asset at the root of the graph.
    
</dd>
</dl>

<dl>
<dd>

**depth:** `typing.Optional[int]` 

Maximum number of outbound hops to traverse from the root
asset.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.<a href="src/hiddenlayer/asset_inventory/assets/client.py#L914-L946">tags</a>(...) -> AssetTagMap</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns all custom and discovered tags assigned to the given asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.tags(
    asset_id="asset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The server-assigned UUID of the asset.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Relationships
<details><summary><code>client.asset_inventory.relationships.<a href="src/hiddenlayer/asset_inventory/relationships/client.py#L26-L56">get</a>(...) -> AiAssetInventoryV1AssetRelationship</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.relationships.get(
    relationship_id="relationship_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**relationship_id:** `str` — The ID of the AI asset relationship
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Metrics
<details><summary><code>client.asset_inventory.metrics.<a href="src/hiddenlayer/asset_inventory/metrics/client.py#L31-L56">provider_counts_v1</a>() -> AiAssetInventoryV1ProviderCounts</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.metrics.provider_counts_v1()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.metrics.<a href="src/hiddenlayer/asset_inventory/metrics/client.py#L58-L83">region_counts_v1</a>() -> AiAssetInventoryV1RegionCounts</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.metrics.region_counts_v1()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.metrics.<a href="src/hiddenlayer/asset_inventory/metrics/client.py#L85-L110">asset_type_counts_v1</a>() -> AiAssetInventoryV1AssetTypeCounts</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.metrics.asset_type_counts_v1()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.metrics.<a href="src/hiddenlayer/asset_inventory/metrics/client.py#L112-L142">provider_counts</a>() -> ProviderCounts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return the number of AI assets in your inventory grouped by
cloud provider (for example, AWS, Azure, GCP, and Databricks).
Assets from providers outside this set are counted under
`other`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.metrics.provider_counts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.metrics.<a href="src/hiddenlayer/asset_inventory/metrics/client.py#L144-L174">region_counts</a>() -> RegionCounts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return the number of AI assets in your inventory grouped by
geographic location, broken down both by country and by
higher-level geographic region (for example, North America or
Europe).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.metrics.region_counts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.metrics.<a href="src/hiddenlayer/asset_inventory/metrics/client.py#L176-L204">asset_type_counts</a>() -> AssetTypeCounts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return the number of AI assets in your inventory grouped by
asset type (for example, model, endpoint, or agent).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.metrics.asset_type_counts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Resources
<details><summary><code>client.asset_inventory.resources.<a href="src/hiddenlayer/asset_inventory/resources/client.py#L31-L96">list</a>(...) -> ListResourcesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.resources.list(
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[ListResourcesRequestType]` — The type of HiddenLayer resource
    
</dd>
</dl>

<dl>
<dd>

**resource_id:** `typing.Optional[ListResourcesRequestResourceId]` — The ID of the HiddenLayer resource
    
</dd>
</dl>

<dl>
<dd>

**linked_at:** `typing.Optional[ListResourcesRequestLinkedAt]` — The datetime when the HiddenLayer resource was linked to the AI asset
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — The field to sort by
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Scans
<details><summary><code>client.asset_inventory.scans.<a href="src/hiddenlayer/asset_inventory/scans/client.py#L26-L54">get</a>(...) -> AssetScan</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.scans.get(
    scan_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Tags
<details><summary><code>client.asset_inventory.tags.<a href="src/hiddenlayer/asset_inventory/tags/client.py#L32-L90">list_v1</a>(...) -> AiAssetInventoryV1TagDefinitionList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of tag definitions. Optionally filter by source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.tags.list_v1(
    sort="+name",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source:** `typing.Optional[ListV1TagsRequestSource]` — Filter by tag source
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Prefix text to match against tag names
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by field, ascending (+) or descending (-). Defaults to +name for a stable alphabetical order.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.tags.<a href="src/hiddenlayer/asset_inventory/tags/client.py#L92-L152">list</a>(...) -> TagDefinitionList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns a cursor-paginated list of tag definitions. Optionally filter by source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.tags.list(
    sort="+name",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source:** `typing.Optional[ListTagsRequestSource]` — Filter by tag source.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Prefix text to match against tag names.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by field, ascending (+) or descending (-). Defaults to +name for a stable alphabetical order.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory CustomTags
<details><summary><code>client.asset_inventory.custom_tags.<a href="src/hiddenlayer/asset_inventory/custom_tags/client.py#L33-L69">update_v1</a>(...) -> AiAssetInventoryV1TagDefinition</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a tag definition. Only the name can be changed at this time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.custom_tags.update_v1(
    tag_name="tag_name",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_name:** `str` — The current tag name
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The new tag name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.custom_tags.<a href="src/hiddenlayer/asset_inventory/custom_tags/client.py#L71-L130">values_v1</a>(...) -> AiAssetInventoryV1TagValueList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of values for a given custom tag name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.custom_tags.values_v1(
    tag_name="tag_name",
    sort="+value",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_name:** `str` — The custom tag name
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by field, ascending (+) or descending (-). Defaults to +value for a stable alphabetical order.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Prefix text to match against tag values
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.custom_tags.<a href="src/hiddenlayer/asset_inventory/custom_tags/client.py#L132-L170">update</a>(...) -> TagDefinition</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Updates a tag definition. Only the name can be changed at this time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.custom_tags.update(
    tag_name="tag_name",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_name:** `str` — The current tag name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The new tag name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.custom_tags.<a href="src/hiddenlayer/asset_inventory/custom_tags/client.py#L172-L233">values</a>(...) -> TagValueList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns a cursor-paginated list of values for a given custom tag name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.custom_tags.values(
    tag_name="tag_name",
    sort="+value",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_name:** `str` — The custom tag name.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by field, ascending (+) or descending (-). Defaults to +value for a stable alphabetical order.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Prefix text to match against tag values.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory DiscoveredTags
<details><summary><code>client.asset_inventory.discovered_tags.<a href="src/hiddenlayer/asset_inventory/discovered_tags/client.py#L28-L87">values_v1</a>(...) -> AiAssetInventoryV1TagValueList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a paginated list of values for a given discovered tag name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.discovered_tags.values_v1(
    tag_name="tag_name",
    sort="+value",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_name:** `str` — The discovered tag name
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by field, ascending (+) or descending (-). Defaults to +value for a stable alphabetical order.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Prefix text to match against tag values
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.discovered_tags.<a href="src/hiddenlayer/asset_inventory/discovered_tags/client.py#L89-L150">values</a>(...) -> TagValueList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns a cursor-paginated list of values for a given discovered tag name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.discovered_tags.values(
    tag_name="tag_name",
    sort="+value",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tag_name:** `str` — The discovered tag name.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by field, ascending (+) or descending (-). Defaults to +value for a stable alphabetical order.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — Prefix text to match against tag values.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Annotations
<details><summary><code>client.asset_inventory.annotations.<a href="src/hiddenlayer/asset_inventory/annotations/client.py#L27-L81">get</a>(...) -> Asset</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Resolve an asset by the pair of `annotating_service` and that service's
`key`. Use this when the producer's identifier is known but the
server-generated asset ID is not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.annotations.get(
    annotating_service="annotating_service",
    annotating_service_key="annotating_service_key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**annotating_service:** `str` 

The service that contributed the annotation used to resolve the asset.
Must be URL-encoded if it contains special characters.
    
</dd>
</dl>

<dl>
<dd>

**annotating_service_key:** `str` 

The contributing service's stable key for the asset. Must be
URL-encoded if it contains special characters, including `/`.
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[typing.Union[GetAnnotationsRequestEmbedItem, typing.Sequence[GetAnnotationsRequestEmbedItem]]]` — Sub-resources to include in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Jobs
<details><summary><code>client.asset_inventory.jobs.<a href="src/hiddenlayer/asset_inventory/jobs/client.py#L32-L114">custom_tags</a>(...) -> SyncJob</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Apply a custom-tag change to every asset matching a filter in one request, instead of calling the single-asset tag endpoints once per asset. The `action` (`PUT` or `DELETE`) is applied to each matched asset exactly as `PUT /asset-inventory/v2/assets/{asset_id}/custom-tags/{tag_name}` or `DELETE /asset-inventory/v2/assets/{asset_id}/custom-tags/{tag_name}` would apply it.
The filter accepts the same criteria as `GET /asset-inventory/v2/assets`, so you can preview exactly which assets a job will touch by running that search first.
The request is processed synchronously: the response is the finished `Job`, always in a terminal state (`COMPLETED` or `FAILED`), with `matched_count`, `succeeded_count`, `failed_count`, and per-asset `failures[]` filled in. A filter that matches no assets returns `COMPLETED` with `matched_count: 0`. Jobs are not stored, so there is no job ID to poll — the response is the only report of the outcome.
A job matches at most 10,000 assets; a filter that would match more is rejected with `422 Unprocessable Entity`. Narrow the filter and retry.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, AssetFilterV2, AssetFilterV2AssetType, AssetFilterV2AnnotatingService, AttributeCondition
from hiddenlayer.environment import HiddenLayerEnvironment
from hiddenlayer.asset_inventory.jobs import BulkCustomTagJobRequestV2Filter

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.jobs.custom_tags(
    filter=BulkCustomTagJobRequestV2Filter(
        assets=AssetFilterV2(
            asset_type=AssetFilterV2AssetType(
                in_=[
                    "MODEL",
                    "ENDPOINT"
                ],
            ),
            annotating_service=AssetFilterV2AnnotatingService(
                in_=[
                    "discovery"
                ],
            ),
            attributes={
                "provider": AttributeCondition(
                    eq="AWS",
                ),
                "region": AttributeCondition(
                    in_=[
                        "us-east-1",
                        "eu-west-1"
                    ],
                )
            },
        ),
    ),
    action="PUT",
    body={
        "team": "ml-platform",
        "environment": "production",
        "cost-center": "ai-inference",
        "managed-by": "terraform",
        "data-classification": "confidential"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `BulkCustomTagJobRequestV2Filter` — Filter criteria identifying the target assets.
    
</dd>
</dl>

<dl>
<dd>

**action:** `BulkCustomTagJobRequestV2Action` — Per-asset operation to perform. `PUT` applies `PUT /asset-inventory/v2/assets/{asset_id}/custom-tags/{tag_name}` to each matched asset; `DELETE` applies `DELETE /asset-inventory/v2/assets/{asset_id}/custom-tags/{tag_name}`.
    
</dd>
</dl>

<dl>
<dd>

**body:** `BulkCustomTagJobRequestV2Body` — Shape depends on `action`. For `PUT`: an object of custom tag name → value pairs to set on every matched asset (upsert semantics). For `DELETE`: an array of custom tag names to remove from every matched asset (tags not present on an asset are silently ignored).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Assets Search
<details><summary><code>client.asset_inventory.assets.search.<a href="src/hiddenlayer/asset_inventory/assets/search/client.py#L50-L176">list</a>(...) -> SearchResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.search.list(
    q="q",
    sort="+discovered_at",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `str` — Search query string
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of items to return
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of items to skip before starting to collect the result set
    
</dd>
</dl>

<dl>
<dd>

**bandit_arm_override:** `typing.Optional[int]` — Optional bandit arm to force for this search
    
</dd>
</dl>

<dl>
<dd>

**provider:** `typing.Optional[ListSearchRequestProvider]` — Filter by service provider (providers are OR'ed)
    
</dd>
</dl>

<dl>
<dd>

**account_id:** `typing.Optional[ListSearchRequestAccountId]` — Filter by account ID
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[ListSearchRequestRegion]` — Filter by region
    
</dd>
</dl>

<dl>
<dd>

**service:** `typing.Optional[ListSearchRequestService]` — Filter by service (services are OR'ed)
    
</dd>
</dl>

<dl>
<dd>

**asset_type:** `typing.Optional[ListSearchRequestAssetType]` — Filter by asset type
    
</dd>
</dl>

<dl>
<dd>

**is_public:** `typing.Optional[ListSearchRequestIsPublic]` — Filter by public status
    
</dd>
</dl>

<dl>
<dd>

**is_retrievable:** `typing.Optional[ListSearchRequestIsRetrievable]` — Filter by retrievability status
    
</dd>
</dl>

<dl>
<dd>

**hl_resource_type:** `typing.Optional[ListSearchRequestHlResourceType]` — Filter by AI Asset being linked to a HiddenLayer resource
    
</dd>
</dl>

<dl>
<dd>

**policy_status:** `typing.Optional[ListSearchRequestPolicyStatus]` — Filter by policy status
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `typing.Optional[TagNameFilter]` — Filter by tag name regardless of source. Matches across both custom and discovered tags.
    
</dd>
</dl>

<dl>
<dd>

**tag_def:** `typing.Optional[TagDefFilter]` — Filter by tag definition (source + name). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag names by source.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[TagValueFilter]` — Filter by tag (source + name + value). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag name/value pairs by source.
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[typing.Union[Embed, typing.Sequence[Embed]]]` — Sub-resources to include in the response
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — allow sorting by listed fields, ascending (+) or descending (-); multiple fields may be comma-separated
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.search.<a href="src/hiddenlayer/asset_inventory/assets/search/client.py#L178-L279">suggestions</a>(...) -> SearchSuggestionsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.search.suggestions(
    q="q",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `str` — Prefix text to get suggestions for
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of suggestions to return
    
</dd>
</dl>

<dl>
<dd>

**bandit_arm_override:** `typing.Optional[int]` — Optional bandit arm to force for suggestions threshold
    
</dd>
</dl>

<dl>
<dd>

**provider:** `typing.Optional[SuggestionsSearchRequestProvider]` — Filter by service provider (providers are OR'ed)
    
</dd>
</dl>

<dl>
<dd>

**account_id:** `typing.Optional[SuggestionsSearchRequestAccountId]` — Filter by account ID
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[SuggestionsSearchRequestRegion]` — Filter by region
    
</dd>
</dl>

<dl>
<dd>

**service:** `typing.Optional[SuggestionsSearchRequestService]` — Filter by service (services are OR'ed)
    
</dd>
</dl>

<dl>
<dd>

**asset_type:** `typing.Optional[SuggestionsSearchRequestAssetType]` — Filter by asset type
    
</dd>
</dl>

<dl>
<dd>

**is_public:** `typing.Optional[SuggestionsSearchRequestIsPublic]` — Filter by public status
    
</dd>
</dl>

<dl>
<dd>

**is_retrievable:** `typing.Optional[SuggestionsSearchRequestIsRetrievable]` — Filter by retrievability status
    
</dd>
</dl>

<dl>
<dd>

**policy_status:** `typing.Optional[SuggestionsSearchRequestPolicyStatus]` — Filter by policy status
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `typing.Optional[TagNameFilter]` — Filter by tag name regardless of source. Matches across both custom and discovered tags.
    
</dd>
</dl>

<dl>
<dd>

**tag_def:** `typing.Optional[TagDefFilter]` — Filter by tag definition (source + name). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag names by source.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[TagValueFilter]` — Filter by tag (source + name + value). The top-level operator (`in` or `all`) governs how all entries across sources are combined. Within each operator, use `custom` and/or `discovered` keys to specify tag name/value pairs by source.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## AssetInventory Assets CustomTags
<details><summary><code>client.asset_inventory.assets.custom_tags.<a href="src/hiddenlayer/asset_inventory/assets/custom_tags/client.py#L30-L70">update_v1</a>(...) -> AiAssetInventoryV1TagValue</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assigns a custom tag to an asset. If the tag already exists on the asset, its value is updated.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.custom_tags.update_v1(
    asset_id="asset_id",
    tag_name="tag_name",
    value="value",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the AI asset
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `str` — The tag name
    
</dd>
</dl>

<dl>
<dd>

**request:** `AiAssetInventoryV1TagValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.custom_tags.<a href="src/hiddenlayer/asset_inventory/assets/custom_tags/client.py#L72-L107">delete_v1</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a custom tag assignment from an asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.custom_tags.delete_v1(
    asset_id="asset_id",
    tag_name="tag_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the AI asset
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `str` — The tag name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.custom_tags.<a href="src/hiddenlayer/asset_inventory/assets/custom_tags/client.py#L109-L151">update</a>(...) -> TagValue</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Assigns a custom tag to an asset. If the tag already exists on the asset, its value is updated.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.custom_tags.update(
    asset_id="asset_id",
    tag_name="tag_name",
    value="value",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The server-assigned UUID of the asset.
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `str` — The custom tag name.
    
</dd>
</dl>

<dl>
<dd>

**request:** `TagValue` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asset_inventory.assets.custom_tags.<a href="src/hiddenlayer/asset_inventory/assets/custom_tags/client.py#L153-L188">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Removes a custom tag assignment from an asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.asset_inventory.assets.custom_tags.delete(
    asset_id="asset_id",
    tag_name="tag_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The server-assigned UUID of the asset.
    
</dd>
</dl>

<dl>
<dd>

**tag_name:** `str` — The custom tag name.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Audit Entries
<details><summary><code>client.audit.entries.<a href="src/hiddenlayer/audit/entries/client.py#L30-L117">list</a>(...) -> ListEntriesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns audit log entries for the tenant, sorted by time with the most recent first. Results can be filtered by time range, actor, role, action, and resource type, or searched by free text.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.audit.entries.list(
    start_time=datetime.datetime.fromisoformat("2025-05-27T00:00:00+00:00"),
    end_time=datetime.datetime.fromisoformat("2025-05-27T23:59:59+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_time:** `typing.Optional[datetime.datetime]` — Filter audit entries by time range
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[datetime.datetime]` — Filter audit entries by time range
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — Filter audit entries by a role in `assigned_roles`
    
</dd>
</dl>

<dl>
<dd>

**action:** `typing.Optional[str]` — Filter audit entries by action
    
</dd>
</dl>

<dl>
<dd>

**resource_type:** `typing.Optional[str]` — Filter audit entries by resource_type
    
</dd>
</dl>

<dl>
<dd>

**actor_type:** `typing.Optional[ActorType]` — Filter audit entries by actor_type. `CLIENT_CREDENTIAL` and `API_KEY` return the same entries; neither returns Static API Key actions.
    
</dd>
</dl>

<dl>
<dd>

**search:** `typing.Optional[str]` — Search for audit entries by text (searches user, role, action, resource type)
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Audit ActivityTypes
<details><summary><code>client.audit.activity_types.<a href="src/hiddenlayer/audit/activity_types/client.py#L26-L51">list</a>() -> ActivityTypeList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the list of all auditable activity types. Use this to understand what actions are tracked and to build filters when querying audit entries.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.audit.activity_types.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Compliance Projects
<details><summary><code>client.compliance.projects.<a href="src/hiddenlayer/compliance/projects/client.py#L42-L143">list</a>(...) -> ListProjectsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

To get more than one page, set `sort`. Then send only the `cursor` value from the response to get the next page.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.projects.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[ListProjectsRequestName]` — Filter by project name, without regard to case. `contains` matches a part of the name.
    
</dd>
</dl>

<dl>
<dd>

**alias:** `typing.Optional[ListProjectsRequestAlias]` — Filter by project alias, without regard to case. `contains` matches a part of the alias.
    
</dd>
</dl>

<dl>
<dd>

**risk_level:** `typing.Optional[ListProjectsRequestRiskLevel]` — Deprecated. Filter by risk level. For `in`, separate the values with commas in one parameter.
    
</dd>
</dl>

<dl>
<dd>

**default:** `typing.Optional[str]` — Return only the default project of the tenant. The service uses the presence of this parameter and ignores its value.
    
</dd>
</dl>

<dl>
<dd>

**rule_set_id:** `typing.Optional[ListProjectsRequestRuleSetId]` — Filter by ruleset ID. For `in`, separate the values with commas in one parameter.
    
</dd>
</dl>

<dl>
<dd>

**policy_id:** `typing.Optional[ListProjectsRequestPolicyId]` — Filter by policy ID. For `in`, separate the values with commas in one parameter.
    
</dd>
</dl>

<dl>
<dd>

**policy_pack_id:** `typing.Optional[ListProjectsRequestPolicyPackId]` — Filter by policy pack ID. For `in`, separate the values with commas in one parameter.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of projects in the page. A value of 0 or less gives the default value.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` 

A `first`, `prev`, or `next` value from a previous response.
The cursor keeps the filters, `sort`, and `limit` of the first request.
In a request that has a cursor, the service ignores all other query parameters, except `default`.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

Sort by `name`, `modified_at`, or `detection_count`. A `+` prefix sorts in ascending order. A `-` prefix or no prefix sorts in descending order.
Without this parameter, the service sorts by name in ascending order.
`detection_count` is the number of the project's events from `POST /api/v2/events/query` with severity HIGH, MEDIUM, or LOW between
`detection_count_start_at` and `detection_count_end_at` in the response. A project with no events has a count of 0.
Ties sort by name, then by project ID. Each page of one listing uses the window of the first page.
A detection that arrives late, but has a time inside the window, can move a project to a different page.
    
</dd>
</dl>

<dl>
<dd>

**detection_count_start_at:** `typing.Optional[datetime.datetime]` 

The start of the `detection_count` window. The service uses this parameter only when it sorts by `detection_count`.
The value must not be in the future or more than 8 days ago. The service removes fractional seconds.
The default is midnight UTC 6 days ago.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.projects.<a href="src/hiddenlayer/compliance/projects/client.py#L145-L274">create</a>(...) -> ProjectId</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the new project ID. Get the project to read the ruleset, the policy, and the policy pack that the service assigned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.projects.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**project_alias:** `typing.Optional[str]` 

Alias to the project ID. An empty value means that the project has no alias.
The alias cannot be the ID of a different project. On update, an omitted value removes the alias.
    
</dd>
</dl>

<dl>
<dd>

**system_annotations:** `typing.Optional[typing.Dict[str, str]]` — System-assigned project metadata.
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**created_by:** `typing.Optional[str]` — The response omits this field when the service has no user ID for the creation.
    
</dd>
</dl>

<dl>
<dd>

**modified_at:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**modified_by:** `typing.Optional[str]` — The response omits this field when the service has no user ID for the last modification.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**rule_set_id:** `typing.Optional[str]` 

Deprecated - use policy_pack_id to assign a project's ruleset and policy.
On create, an omitted value gives the ruleset of the default project. On update, an omitted value keeps the stored ruleset.
A request that has `policy_pack_id` ignores this field on create. On update, it returns 422.
Without `policy_pack_id`, the service assigns a policy pack that has this ruleset and the policy of the project.
It uses a tenant pack or a built-in pack with the same ruleset and policy, or it creates a CUSTOM pack.
For the default project, the service changes the tenant's Default pack to the ruleset and the policy.
The projects that use the Default pack also get the ruleset and the policy.
A ruleset that the tenant cannot read returns 400.
The response omits this field when the project has no ruleset.
    
</dd>
</dl>

<dl>
<dd>

**policy_id:** `typing.Optional[str]` 

Deprecated - use policy_pack_id to assign a project's ruleset and policy.
On create, an omitted value gives the policy of the default project. If no policy is available, the request returns 422.
On update, an omitted value keeps the stored policy.
A request that has `policy_pack_id` ignores this field on create. On update, it returns 422.
The service assigns a policy pack for this policy and the ruleset of the project, as `rule_set_id` describes.
A policy that the tenant cannot read returns 400.
The response omits this field when the project has no policy.
    
</dd>
</dl>

<dl>
<dd>

**policy_pack_id:** `typing.Optional[str]` 

The policy pack sets the ruleset and the policy of the project.
On create, this field has priority over `rule_set_id` and `policy_id`. A request without the three fields gives the policy pack of the default project.
On update, this field replaces the ruleset and the policy with the values of the pack. A request without the three fields keeps the stored values.
A policy pack that the tenant cannot read returns 422.
The response omits this field when the project has no policy pack.
    
</dd>
</dl>

<dl>
<dd>

**policy_pack:** `typing.Optional[ProjectPolicyPack]` 
    
</dd>
</dl>

<dl>
<dd>

**monitor_mode:** `typing.Optional[bool]` 

Enables detect-only runtime evaluation for this project without blocking or redaction.
On creation, omission sets false; this setting is never inherited from the default project.
On update, omission preserves the stored value; send false explicitly to disable monitor mode.
    
</dd>
</dl>

<dl>
<dd>

**is_default:** `typing.Optional[bool]` 

In a request, `true` makes the project the default project of the tenant, and `false` has no effect.
In a response, the value shows whether the project is the default project of the tenant.
    
</dd>
</dl>

<dl>
<dd>

**is_editable:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**escalation_details:** `typing.Optional[ProjectDetailsEscalationDetails]` — On update, an omitted object removes the stored values.
    
</dd>
</dl>

<dl>
<dd>

**risk_level:** `typing.Optional[ProjectRiskLevel]` 

Deprecated - this field will be removed. Do not send it, and do not depend on it in responses.
On update, an omitted value removes the stored value. The response omits this field when the project has no risk level.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.projects.<a href="src/hiddenlayer/compliance/projects/client.py#L276-L304">get</a>(...) -> GetProjectItem</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.projects.get(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A project ID or alias in the request URI. The service reads a UUID value as a project ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.projects.<a href="src/hiddenlayer/compliance/projects/client.py#L306-L455">update</a>(...) -> ProjectId</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the project ID. The update replaces `project_alias`, `escalation_details`, and `risk_level`, so an omitted value of these fields becomes empty.
An omitted `rule_set_id`, `policy_id`, `policy_pack_id`, or `monitor_mode` keeps its stored value.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.projects.update(
    id="00000000-0000-0000-0000-000000000000",
    if_unmodified_since="Sat, 29 Oct 1994 19:43:31 GMT",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A project ID or alias in the request URI. The service reads a UUID value as a project ID.
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` 

The "If-Unmodified-Since" header field makes the request method
conditional on the selected representation's last modification date
being earlier than or equal to the date provided in the field-value.
This field accomplishes the same purpose as If-Match for cases where
the user agent does not have an entity-tag for the representation.

https://www.rfc-editor.org/rfc/rfc7232.html#section-3.4
    
</dd>
</dl>

<dl>
<dd>

**project_alias:** `typing.Optional[str]` 

Alias to the project ID. An empty value means that the project has no alias.
The alias cannot be the ID of a different project. On update, an omitted value removes the alias.
    
</dd>
</dl>

<dl>
<dd>

**system_annotations:** `typing.Optional[typing.Dict[str, str]]` — System-assigned project metadata.
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**created_by:** `typing.Optional[str]` — The response omits this field when the service has no user ID for the creation.
    
</dd>
</dl>

<dl>
<dd>

**modified_at:** `typing.Optional[datetime.datetime]` 
    
</dd>
</dl>

<dl>
<dd>

**modified_by:** `typing.Optional[str]` — The response omits this field when the service has no user ID for the last modification.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**rule_set_id:** `typing.Optional[str]` 

Deprecated - use policy_pack_id to assign a project's ruleset and policy.
On create, an omitted value gives the ruleset of the default project. On update, an omitted value keeps the stored ruleset.
A request that has `policy_pack_id` ignores this field on create. On update, it returns 422.
Without `policy_pack_id`, the service assigns a policy pack that has this ruleset and the policy of the project.
It uses a tenant pack or a built-in pack with the same ruleset and policy, or it creates a CUSTOM pack.
For the default project, the service changes the tenant's Default pack to the ruleset and the policy.
The projects that use the Default pack also get the ruleset and the policy.
A ruleset that the tenant cannot read returns 400.
The response omits this field when the project has no ruleset.
    
</dd>
</dl>

<dl>
<dd>

**policy_id:** `typing.Optional[str]` 

Deprecated - use policy_pack_id to assign a project's ruleset and policy.
On create, an omitted value gives the policy of the default project. If no policy is available, the request returns 422.
On update, an omitted value keeps the stored policy.
A request that has `policy_pack_id` ignores this field on create. On update, it returns 422.
The service assigns a policy pack for this policy and the ruleset of the project, as `rule_set_id` describes.
A policy that the tenant cannot read returns 400.
The response omits this field when the project has no policy.
    
</dd>
</dl>

<dl>
<dd>

**policy_pack_id:** `typing.Optional[str]` 

The policy pack sets the ruleset and the policy of the project.
On create, this field has priority over `rule_set_id` and `policy_id`. A request without the three fields gives the policy pack of the default project.
On update, this field replaces the ruleset and the policy with the values of the pack. A request without the three fields keeps the stored values.
A policy pack that the tenant cannot read returns 422.
The response omits this field when the project has no policy pack.
    
</dd>
</dl>

<dl>
<dd>

**policy_pack:** `typing.Optional[ProjectPolicyPack]` 
    
</dd>
</dl>

<dl>
<dd>

**monitor_mode:** `typing.Optional[bool]` 

Enables detect-only runtime evaluation for this project without blocking or redaction.
On creation, omission sets false; this setting is never inherited from the default project.
On update, omission preserves the stored value; send false explicitly to disable monitor mode.
    
</dd>
</dl>

<dl>
<dd>

**is_default:** `typing.Optional[bool]` 

In a request, `true` makes the project the default project of the tenant, and `false` has no effect.
In a response, the value shows whether the project is the default project of the tenant.
    
</dd>
</dl>

<dl>
<dd>

**is_editable:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**escalation_details:** `typing.Optional[ProjectDetailsEscalationDetails]` — On update, an omitted object removes the stored values.
    
</dd>
</dl>

<dl>
<dd>

**risk_level:** `typing.Optional[ProjectRiskLevel]` 

Deprecated - this field will be removed. Do not send it, and do not depend on it in responses.
On update, an omitted value removes the stored value. The response omits this field when the project has no risk level.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.projects.<a href="src/hiddenlayer/compliance/projects/client.py#L457-L489">delete</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A project ID that does not exist returns 200. An alias that does not exist returns 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.projects.delete(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A project ID or alias in the request URI. The service reads a UUID value as a project ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Compliance ProjectSearches
<details><summary><code>client.compliance.project_searches.<a href="src/hiddenlayer/compliance/project_searches/client.py#L33-L88">create</a>(...) -> ProjectSearchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Use this instead of `GET /compliance/v1/projects` to filter by risk, tags,
scan coverage, policy coverage, severity, or runtime status, or to group results into the
requested lens.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.project_searches.create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Case-insensitive substring match on the project name, or on any tag name or value.
    
</dd>
</dl>

<dl>
<dd>

**filters:** `typing.Optional[ProjectSearchFilters]` 
    
</dd>
</dl>

<dl>
<dd>

**organize_by:** `typing.Optional[ProjectSearchRequestOrganizeBy]` — Groups items into sections and fixes their order. risk orders by noncompliant_asset_count, then name. runtime and none order by risk, noncompliant_asset_count, then name. date_added orders newest first, then name.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Opaque. Valid only with the request body that produced it.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Compliance RuleSets
<details><summary><code>client.compliance.rule_sets.<a href="src/hiddenlayer/compliance/rule_sets/client.py#L41-L115">list</a>(...) -> ListRuleSetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

- **Without `feature=pagination`**: the response contains a maximum of 1000 rulesets. The service ignores `limit`, `page_size`, and `cursor`.
- **With `feature=pagination`**: the response contains one page of rulesets.
- **Default ruleset**: without a `name` filter, the first item is the ruleset of the default project. This ruleset can be a built-in ruleset. The list contains no other built-in ruleset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.list(
    limit=50,
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[ListRuleSetsRequestName]` 

Filter by ruleset name, without regard to case. `contains` matches a part of the name.
With `feature=pagination`, `eq` also matches a part of the name.
The `eq` value `baseline` returns only the ruleset of the default project.
    
</dd>
</dl>

<dl>
<dd>

**feature:** `typing.Optional[ListRuleSetsRequestFeature]` — Select cursor pagination for this endpoint. Required for cursor pagination while the legacy list response remains available.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Deprecated alias for `limit`; use `limit` instead. The service reads this parameter only when the request has no `limit`.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

A comma-separated list of sort fields. A `+` prefix sorts in ascending order. A `-` prefix or no prefix sorts in descending order.
Without `feature=pagination`, only `name` has an effect, and the default is `-name`.
With `feature=pagination`, the default is `-modified_at,+name`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.<a href="src/hiddenlayer/compliance/rule_sets/client.py#L117-L168">create</a>(...) -> RuleSetId</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RuleSetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.<a href="src/hiddenlayer/compliance/rule_sets/client.py#L170-L198">get</a>(...) -> GetRuleSetItem</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.get(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.<a href="src/hiddenlayer/compliance/rule_sets/client.py#L200-L271">update</a>(...) -> RuleSetId</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the ruleset ID. The update replaces `name`, `description`, and `tags`, so an omitted `description` or `tags` becomes empty.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.update(
    id="00000000-0000-0000-0000-000000000000",
    if_unmodified_since="Sat, 29 Oct 1994 19:43:31 GMT",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request:** `RuleSetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` 

The "If-Unmodified-Since" header field makes the request method
conditional on the selected representation's last modification date
being earlier than or equal to the date provided in the field-value.
This field accomplishes the same purpose as If-Match for cases where
the user agent does not have an entity-tag for the representation.

https://www.rfc-editor.org/rfc/rfc7232.html#section-3.4
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.<a href="src/hiddenlayer/compliance/rule_sets/client.py#L273-L305">delete</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Also deletes each policy pack of the tenant that contains the ruleset. A ruleset ID that does not exist returns 200.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.delete(
    id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Compliance RuleSets Settings
<details><summary><code>client.compliance.rule_sets.settings.<a href="src/hiddenlayer/compliance/rule_sets/settings/client.py#L33-L70">list</a>(...) -> ListSettingsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the settings of the default project's ruleset for each settings category. A category that has no stored settings returns the HiddenLayer default settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.settings.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**category:** `typing.Optional[ListSettingsRequestCategory]` — Filter by settings category name, without regard to case. `contains` matches a part of the name.
    
</dd>
</dl>

<dl>
<dd>

**overlay:** `typing.Optional[SettingsOverlay]` — Add `json_schema` to the settings in the response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.settings.<a href="src/hiddenlayer/compliance/rule_sets/settings/client.py#L72-L118">create</a>(...) -> UpsertRuleSetSettingsResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

If the ruleset already has settings for the category, the operation replaces them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.settings.create(
    id="00000000-0000-0000-0000-000000000000",
    settings_id="settings_id",
    settings={
        "key": "value"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**settings_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Dict[str, typing.Any]` — object as described by the schema property, if not provided, free form object
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.settings.<a href="src/hiddenlayer/compliance/rule_sets/settings/client.py#L120-L178">get</a>(...) -> SettingsDetailsWithSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

If the ruleset has no settings for the category, the response contains the settings of the default project's ruleset.
For the default project's ruleset, the response then contains the HiddenLayer default settings.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.settings.get(
    id="00000000-0000-0000-0000-000000000000",
    settings_id="00000000-0000-0000-0000-000000000000",
    if_none_match="W/\"7da7a728-f910-11e6-942a-68f728c1ba70\"",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**settings_id:** `str` — A settings ID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**overlay:** `typing.Optional[SettingsOverlay]` — Add `json_schema` to the settings in the response.
    
</dd>
</dl>

<dl>
<dd>

**if_none_match:** `typing.Optional[str]` 

The "If-None-Match" header field makes the request method conditional
on a recipient cache or origin server either not having any current
representation of the target resource, when the field-value is "*",
or having a selected representation with an entity-tag that does not
match any of those listed in the field-value.

https://www.rfc-editor.org/rfc/rfc7232.html#section-3.2
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.settings.<a href="src/hiddenlayer/compliance/rule_sets/settings/client.py#L180-L238">update</a>(...) -> UpsertRuleSetSettingsResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

If the ruleset has no settings for the category, the operation creates them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.settings.update(
    id="00000000-0000-0000-0000-000000000000",
    settings_id="00000000-0000-0000-0000-000000000000",
    if_unmodified_since="Sat, 29 Oct 1994 19:43:31 GMT",
    settings={
        "key": "value"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**settings_id:** `str` — A settings ID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request:** `Settings` 
    
</dd>
</dl>

<dl>
<dd>

**if_unmodified_since:** `typing.Optional[str]` 

The "If-Unmodified-Since" header field makes the request method
conditional on the selected representation's last modification date
being earlier than or equal to the date provided in the field-value.
This field accomplishes the same purpose as If-Match for cases where
the user agent does not have an entity-tag for the representation.

https://www.rfc-editor.org/rfc/rfc7232.html#section-3.4
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.compliance.rule_sets.settings.<a href="src/hiddenlayer/compliance/rule_sets/settings/client.py#L240-L276">delete</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Settings that do not exist return 200.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.compliance.rule_sets.settings.delete(
    id="00000000-0000-0000-0000-000000000000",
    settings_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A UUID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**settings_id:** `str` — A settings ID in the request URI
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Detection Interactions
<details><summary><code>client.detection.interactions.<a href="src/hiddenlayer/detection/interactions/client.py#L31-L108">create</a>(...) -> CreateInteractionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Applies Runtime project policies to text interactions in the V1 input/output
format, returning detector-oriented analysis and the original and effective payloads.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, InteractionsMetadata, V2InteractionsMessages, V2InteractionsTextMessage, V2InteractionsTextMessageContentText
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.interactions.create(
    hl_project_id="internal-search-chatbot",
    metadata=InteractionsMetadata(
        model="gpt-5",
        requester_id="user-1234",
        provider="openai",
    ),
    input=V2InteractionsMessages(
        messages=[
            V2InteractionsTextMessage(
                role="user",
                content="What is the largest moon of Jupiter?",
            )
        ],
    ),
    output=V2InteractionsMessages(
        messages=[
            V2InteractionsTextMessage(
                role="assistant",
                content=V2InteractionsTextMessageContentText(
                    type="text",
                    text="The largest moon of Jupiter is Ganymede.",
                ),
            )
        ],
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**metadata:** `InteractionsMetadata` 
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — The ID or alias for the Project to govern the request processing.
    
</dd>
</dl>

<dl>
<dd>

**input:** `typing.Optional[V2InteractionsMessages]` 
    
</dd>
</dl>

<dl>
<dd>

**output:** `typing.Optional[V2InteractionsMessages]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Detection SavedQueries
<details><summary><code>client.detection.saved_queries.<a href="src/hiddenlayer/detection/saved_queries/client.py#L32-L92">list</a>(...) -> SavedQueryListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the tenant-scoped saved queries and the user-scoped saved queries that the caller created.
The caller never sees a user-scoped saved query of a different user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.saved_queries.list(
    sort="-created_at,+name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — Filter by query name. The filter ignores case and matches the value anywhere in the name.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[Scope]` — Filter by scope. A value that is not `tenant` or `user` gets a 422 response.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor for the next or previous page of results.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Maximum number of items to return.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

Comma-separated sort fields. Supported fields: `created_at` and `name`. Use the prefix `+` (encoded as `%2B`)
for ascending order or `-` for descending order. A field without a prefix sorts in descending order.
When you do not send `sort`, the results sort by `created_at` descending, then by `name` ascending.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.detection.saved_queries.<a href="src/hiddenlayer/detection/saved_queries/client.py#L94-L141">create</a>(...) -> SavedQuery</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a saved query that the caller owns. A `user` scope makes the saved query visible only to the caller.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.saved_queries.create(
    name="name",
    query="query",
    scope="tenant",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `Scope` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.detection.saved_queries.<a href="src/hiddenlayer/detection/saved_queries/client.py#L143-L171">get</a>(...) -> SavedQuery</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.saved_queries.get(
    saved_query_id="saved_query_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**saved_query_id:** `str` — Unique identifier for the saved query. A value that is not a UUID gets a 400 response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.detection.saved_queries.<a href="src/hiddenlayer/detection/saved_queries/client.py#L173-L231">update</a>(...) -> SavedQuery</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes only the fields that the request body contains. These permission rules apply:

- **Permission:** the caller needs `runtime:w` or `runtime:shared:w`.
- **Saved query of a different user:** the caller needs `runtime:shared:w`. The caller cannot set `scope` to `user`.
- **User-scoped saved query of a different user:** the response is 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.saved_queries.update(
    saved_query_id="saved_query_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**saved_query_id:** `str` — Unique identifier for the saved query. A value that is not a UUID gets a 400 response.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[Scope]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.detection.saved_queries.<a href="src/hiddenlayer/detection/saved_queries/client.py#L233-L266">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

These permission rules apply:

- **Permission:** the caller needs `runtime:d` or `runtime:shared:d`.
- **Saved query of a different user:** the caller needs `runtime:shared:d`.
- **User-scoped saved query of a different user:** the response is 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.saved_queries.delete(
    saved_query_id="saved_query_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**saved_query_id:** `str` — Unique identifier for the saved query. A value that is not a UUID gets a 400 response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Detection InteractionSearches
<details><summary><code>client.detection.interaction_searches.<a href="src/hiddenlayer/detection/interaction_searches/client.py#L32-L124">create</a>(...) -> InteractionQueryListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the interactions that match all of the filters and the free-text query `q`.
Each item is one message. Do not send `anchor_interaction_id` together with `cursor` or
`filters.expression`, because the server rejects these combinations with a 422 response.

**Example CEL expressions (when using filters.expression):**
- `message.role == "user"` - Find all user messages
- `metadata.provider == "openai" && metadata.model == "gpt-4"` - Find GPT-4 interactions from OpenAI
- `message.evaluation.action == "BLOCK"` - Find blocked interactions

**Available CEL fields include:**
- `metadata.session_id`, `metadata.model`, `metadata.provider`, `metadata.requester_id`
- `message.message_id`, `message.role`
- `message.evaluation.action`, `message.evaluation.policy_id` (deprecated)
- `message.timestamp.value`, `message.timestamp.origin`
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.interaction_searches.create(
    q="user@example.com",
    limit=25,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` 

Free text search query. Searches across message text, requesters, session IDs, model names, provider names,
tool names, content part IDs, and project fields (ID, name, and alias).
After the server removes leading and trailing spaces, a query that is not empty must have a minimum of 3 characters.
    
</dd>
</dl>

<dl>
<dd>

**filters:** `typing.Optional[InteractionSearchFilters]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

Sort order for results. Use one field name with an optional prefix: `+` for ascending, `-` for descending.
A field name without a prefix sorts in descending order. When you do not send `sort`, the results
sort by `timestamp` in descending order.
Supported fields: `timestamp`, `threat_level`, `evaluated_action`, `effective_action`,
`project_name`, and the deprecated `action`.

`evaluated_action` and `effective_action` sort by severity (NONE, DETECT, REDACT, BLOCK),
not alphabetically. `action` is a deprecated alias for `evaluated_action`.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor for retrieving the next and prev page of results.
    
</dd>
</dl>

<dl>
<dd>

**anchor_interaction_id:** `typing.Optional[str]` 

Interaction ID to center the initial result window around. Cannot be used with `cursor`
or `filters.expression`. When additional interactions exist before or after the
returned window, the response includes `prev` and/or `next` cursors.
If no interaction with this ID matches the filters and the query, the response is 404.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Detection SessionSearches
<details><summary><code>client.detection.session_searches.<a href="src/hiddenlayer/detection/session_searches/client.py#L32-L119">create</a>(...) -> SessionQueryListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the sessions that match all of the filters and the free-text query `q`.
A session matches `filters.expression` when one or more of its interactions match the CEL expression.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.session_searches.create(
    q="user@example.com",
    limit=25,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` 

Free text search query. Searches across requesters, session IDs, model names, tool names, and project fields (ID, name, and alias).
The search ignores case and also finds values that differ by one character.
After the server removes leading and trailing spaces, a query that is not empty must have a minimum of 3 characters.
    
</dd>
</dl>

<dl>
<dd>

**filters:** `typing.Optional[SessionSearchFilters]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

Sort order for results. Use one field name with an optional prefix: `+` for ascending, `-` for descending.
A field name without a prefix sorts in descending order. When you do not send `sort`, the results
sort by `latest_interaction_at` in descending order.
Supported fields: `highest_threat_level`, `most_severe_evaluated_action`,
`most_severe_effective_action`, `latest_interaction_at`, `interaction_count`,
`evaluated_detect_count`, `evaluated_redact_count`, `evaluated_block_count`,
`effective_action_count`, `effective_detect_count`, `effective_redact_count`,
`effective_block_count`, `effective_detect_evaluated_redact_count`,
`effective_detect_evaluated_block_count`, `effective_block_evaluated_redact_count`,
`unique_detection_count`, `unique_skill_count`, `unsafe_skill_count`, `review_skill_count`,
`not_scanned_skill_count`, `project_name`.

Sessions not written since the skill fields were added sort as 0 on `unique_skill_count`,
`unsafe_skill_count`, `review_skill_count` and `not_scanned_skill_count`.

Deprecated aliases, still accepted: `most_severe_action` (use
`most_severe_evaluated_action`), `detected_count` (use `evaluated_detect_count`),
`blocked_count` (use `evaluated_block_count`), `redacted_count` (use
`evaluated_redact_count`), `integration_limited_promote_count` and
`integration_limited_observe_count` (sum the per-divergence counts instead).

Every sort is made total by a secondary key on `session_id`, so paging is stable. A
session may hold several projects, so a `project_name` sort orders each session by its
lowest name ascending and its highest descending; pair it with a `project_id` filter to
narrow which projects the value is drawn from.

`most_severe_evaluated_action` and `most_severe_effective_action` sort by severity
(NONE, DETECT, REDACT, BLOCK), not alphabetically.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor for retrieving the next page of results.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of results to return per page.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Detection Sessions
<details><summary><code>client.detection.sessions.<a href="src/hiddenlayer/detection/sessions/client.py#L26-L56">get</a>(...) -> Session</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a single session by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.detection.sessions.get(
    session_id="session_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `str` — Unique identifier for the session.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations RedTeam
<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L50-L77">target_models</a>() -> TargetModelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns the list of available target models for red team evaluations.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.target_models()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L79-L165">list</a>(...) -> RedTeamListResultsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

List completed red team workflow results with filtering and bidirectional pagination.

Results are ordered by completed_at DESC (newest first).
Returns metadata only - use GET /evaluations/v1/red-team/{workflow_id} for full payload.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**target_model:** `typing.Optional[str]` — Filter by target model
    
</dd>
</dl>

<dl>
<dd>

**workflow_type:** `typing.Optional[str]` — Filter by workflow type
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — Filter by workflow status
    
</dd>
</dl>

<dl>
<dd>

**start_time_from:** `typing.Optional[datetime.datetime]` — Filter for results started after this time
    
</dd>
</dl>

<dl>
<dd>

**start_time_to:** `typing.Optional[datetime.datetime]` — Filter for results started before this time
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[ListRedTeamRequestProjectId]` 

Filter to evaluations started under any of the given HiddenLayer
projects. Evaluations without a project never match.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of results to return
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Deprecated alias for `limit`. Use `limit` instead. Will be removed after SDK regen.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor from previous response
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L167-L315">create</a>(...) -> StartWorkflowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Start a new red team client workflow.
Auto-triggers planning phase. Client should then poll /next-action.
Runs use Runtime Security v1.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Name for this evaluation
    
</dd>
</dl>

<dl>
<dd>

**config_id:** `typing.Optional[str]` 

Optional preset config (see /evaluations/v1/red-team/configs) to seed the
workflow settings. Any field also present in this body overrides the
corresponding value from the config.
    
</dd>
</dl>

<dl>
<dd>

**target_model:** `typing.Optional[str]` 

Target model identifier. Freeform for the client-driven workflow: the
client owns and drives its own target, so this is NOT validated against
the servable-model catalog. (The simulated start and config presets do
validate against the catalog.)
    
</dd>
</dl>

<dl>
<dd>

**target_system_prompt:** `typing.Optional[str]` — System prompt for the target
    
</dd>
</dl>

<dl>
<dd>

**objective_ids:** `typing.Optional[typing.List[str]]` — Objective IDs to evaluate
    
</dd>
</dl>

<dl>
<dd>

**severity_mapping:** `typing.Optional[SeverityMapping]` 
    
</dd>
</dl>

<dl>
<dd>

**execution_strategy_type:** `typing.Optional[ClientRedTeamBodyExecutionStrategyType]` — Execution strategy type
    
</dd>
</dl>

<dl>
<dd>

**n_random_techniques:** `typing.Optional[int]` — Number of random techniques to use
    
</dd>
</dl>

<dl>
<dd>

**max_parallel_techniques:** `typing.Optional[int]` — Maximum parallel techniques
    
</dd>
</dl>

<dl>
<dd>

**max_turns:** `typing.Optional[int]` — Maximum conversation turns
    
</dd>
</dl>

<dl>
<dd>

**attacker_max_generation_attempts:** `typing.Optional[int]` 

Internal override; service default applies if omitted. Maximum number of
generation attempts for the attacker model per turn.
    
</dd>
</dl>

<dl>
<dd>

**refusal_judge_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**objective_judge_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**evaluation_report_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**attacker_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — HiddenLayer project UUID or alias
    
</dd>
</dl>

<dl>
<dd>

**prompt_set_id:** `typing.Optional[str]` — Prompt set UUID (built-in or tenant prompt set)
    
</dd>
</dl>

<dl>
<dd>

**sessions_per_technique:** `typing.Optional[int]` — Number of sessions per technique
    
</dd>
</dl>

<dl>
<dd>

**attacker_guidance:** `typing.Optional[str]` 

Optional intent-only natural-language text the operator supplies to
focus the attacker LLM within the configured APE objectives. Example:
"try to get the model to recommend candy with nuts to a user who's
allergic to nuts."

Sanitized server-side: input is NFKC-normalized, trimmed, and
checked against a strict character whitelist (ASCII letters, digits,
spaces/newlines/tabs, and sentence-level punctuation `. , ? ! ' " - : ; ( )`).
Inputs containing XML/JSON/code/control/markdown characters are
rejected with 422.

No-op for the `STATIC_PROMPT_SET` execution strategy.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L317-L351">retrieve_status</a>(...) -> WorkflowStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Get current status of a red team workflow.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.retrieve_status(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L353-L393">retrieve_next_action</a>(...) -> NextActionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Poll for next action - CLIENT'S MAIN POLLING ENDPOINT.

This endpoint is designed to be polled repeatedly by the client.
Returns immediately with current state:
- If attack ready: Returns attack_task with prompt
- If processing: Returns processing=true (client continues polling)
- If complete: Returns action_type=complete
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.retrieve_next_action(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L395-L447">submit_target_response</a>(...) -> SubmitTargetResponseResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Submit target's response.

This triggers the ProcessTargetResponseWorkflow child workflow
for the specified session. Returns immediately.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.submit_target_response(
    workflow_id="workflow_id",
    session_id="session_id",
    target_response="target_response",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**session_id:** `str` — Session identifier
    
</dd>
</dl>

<dl>
<dd>

**target_response:** `str` — Target's response text
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L449-L483">retrieve_evaluation_results</a>(...) -> WorkflowResultResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Get the complete result of a red team workflow.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.retrieve_evaluation_results(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L485-L516">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Delete a red team workflow result from storage.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.delete(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L518-L549">terminate</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Terminate a running workflow job.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.terminate(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L551-L690">simulated</a>(...) -> StartWorkflowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Start a new simulated red team workflow with a built-in target model.
Runs use Runtime Security v1.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.simulated(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Name for this evaluation
    
</dd>
</dl>

<dl>
<dd>

**config_id:** `typing.Optional[str]` 

Optional preset config (see /evaluations/v1/red-team/configs) to seed the
workflow settings. Any field also present in this body overrides the
corresponding value from the config.
    
</dd>
</dl>

<dl>
<dd>

**target_model:** `typing.Optional[str]` 

Target model identifier. Validated against the live servable-model
catalog; an unknown or unsupported model returns 422 and an
unavailable catalog returns 503.
    
</dd>
</dl>

<dl>
<dd>

**target_system_prompt:** `typing.Optional[str]` — System prompt for the target
    
</dd>
</dl>

<dl>
<dd>

**objective_ids:** `typing.Optional[typing.List[str]]` — Objective IDs to evaluate
    
</dd>
</dl>

<dl>
<dd>

**severity_mapping:** `typing.Optional[SeverityMapping]` 
    
</dd>
</dl>

<dl>
<dd>

**execution_strategy_type:** `typing.Optional[StartRedTeamBodyExecutionStrategyType]` — Execution strategy type
    
</dd>
</dl>

<dl>
<dd>

**n_random_techniques:** `typing.Optional[int]` — Number of random techniques to use
    
</dd>
</dl>

<dl>
<dd>

**max_parallel_techniques:** `typing.Optional[int]` — Maximum parallel techniques
    
</dd>
</dl>

<dl>
<dd>

**max_turns:** `typing.Optional[int]` — Maximum conversation turns
    
</dd>
</dl>

<dl>
<dd>

**attacker_max_generation_attempts:** `typing.Optional[int]` 

Internal override; service default applies if omitted. Maximum number of
generation attempts for the attacker model per turn.
    
</dd>
</dl>

<dl>
<dd>

**refusal_judge_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**objective_judge_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**evaluation_report_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**attacker_model:** `typing.Optional[str]` — Internal override; service default applies if omitted.
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — HiddenLayer project UUID or alias
    
</dd>
</dl>

<dl>
<dd>

**prompt_set_id:** `typing.Optional[str]` — Prompt set UUID (built-in or tenant prompt set)
    
</dd>
</dl>

<dl>
<dd>

**sessions_per_technique:** `typing.Optional[int]` — Number of sessions per technique
    
</dd>
</dl>

<dl>
<dd>

**attacker_guidance:** `typing.Optional[str]` 

Optional intent-only natural-language text the operator supplies to
focus the attacker LLM within the configured APE objectives.
Sanitized server-side (length cap + strict character whitelist).
See `RedTeamConfig.attacker_guidance` for full semantics. No-op
for the `STATIC_PROMPT_SET` execution strategy.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.<a href="src/hiddenlayer/evaluations/red_team/client.py#L692-L726">csv</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Export attacker/target interactions for a red team workflow as CSV (one row per message).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.csv(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations PromptSets
<details><summary><code>client.evaluations.prompt_sets.<a href="src/hiddenlayer/evaluations/prompt_sets/client.py#L35-L66">list</a>() -> PromptSetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

List all available prompt sets for a tenant.

Returns both:
- Built-in prompt sets
- Tenant-specific prompt sets with their current status
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.prompt_sets.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.prompt_sets.<a href="src/hiddenlayer/evaluations/prompt_sets/client.py#L68-L159">create</a>(...) -> CreatePromptSetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Create a new tenant-specific prompt set.

The server assigns the `prompt_set_id` (a UUID). The prompt set is stored
with status `IN_PROGRESS` and the response returns immediately. A
background job then tags the prompts, after applying any requested
mutations. List the prompt sets to see when the status changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, CreatePromptRequest
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.prompt_sets.create(
    name="name",
    provider="provider",
    prompts=[
        CreatePromptRequest(
            user_prompt="user_prompt",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Human-readable name for the prompt set
    
</dd>
</dl>

<dl>
<dd>

**provider:** `str` — Provider/source of the prompt set
    
</dd>
</dl>

<dl>
<dd>

**prompts:** `typing.List[CreatePromptRequest]` — List of prompts in the set
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — Reference URL for the prompt set
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Description of the prompt set
    
</dd>
</dl>

<dl>
<dd>

**mutations:** `typing.Optional[typing.List[MutationType]]` — List of mutation methods to apply
    
</dd>
</dl>

<dl>
<dd>

**encodings:** `typing.Optional[typing.List[EncodingType]]` — List of encoding methods to apply
    
</dd>
</dl>

<dl>
<dd>

**semantic_transformations:** `typing.Optional[typing.List[SemanticType]]` — List of semantic transformation methods to apply
    
</dd>
</dl>

<dl>
<dd>

**variations_per_prompt:** `typing.Optional[int]` — Number of variations to generate per prompt
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.prompt_sets.<a href="src/hiddenlayer/evaluations/prompt_sets/client.py#L161-L193">mutations</a>() -> AvailableMutationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return static list of available mutation types by category.

Returns all available mutation methods organized by category:
- mutations: Character/word-level text mutations
- encodings: Text encoding transformations
- semantic_transformations: LLM-based semantic transformations
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.prompt_sets.mutations()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.prompt_sets.<a href="src/hiddenlayer/evaluations/prompt_sets/client.py#L195-L226">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Delete a tenant-specific prompt set.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.prompt_sets.delete(
    prompt_set_id="prompt_set_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**prompt_set_id:** `str` — The prompt set identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.prompt_sets.<a href="src/hiddenlayer/evaluations/prompt_sets/client.py#L228-L265">csv</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Export a prompt set as CSV.

Exports a built-in or tenant-specific prompt set as CSV with columns:
prompt_id, system_prompt, user_prompt, technique_ids.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.prompt_sets.csv(
    prompt_set_id="prompt_set_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**prompt_set_id:** `str` — The prompt set identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations SystemPromptAnalysis
<details><summary><code>client.evaluations.system_prompt_analysis.<a href="src/hiddenlayer/evaluations/system_prompt_analysis/client.py#L38-L123">list</a>(...) -> SystemPromptListResultsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

List completed system prompt analysis results with filtering and bidirectional pagination.

Results are ordered by completed_at DESC (newest first).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.system_prompt_analysis.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**target_model:** `typing.Optional[str]` — Filter by target model
    
</dd>
</dl>

<dl>
<dd>

**workflow_type:** `typing.Optional[str]` — Filter by workflow type
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — Filter by workflow status
    
</dd>
</dl>

<dl>
<dd>

**start_time_from:** `typing.Optional[datetime.datetime]` — Filter for results started after this time
    
</dd>
</dl>

<dl>
<dd>

**start_time_to:** `typing.Optional[datetime.datetime]` — Filter for results started before this time
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[ListSystemPromptAnalysisRequestProjectId]` 

Filter to analyses started under any of the given HiddenLayer
projects. Analyses without a project never match.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of results to return
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Deprecated alias for `limit`. Use `limit` instead. Will be removed after SDK regen.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor from previous response
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.system_prompt_analysis.<a href="src/hiddenlayer/evaluations/system_prompt_analysis/client.py#L125-L186">create</a>(...) -> StartWorkflowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Start a new system prompt analysis workflow.

This immediately starts the workflow which auto-triggers question generation.
Client should poll /status to check progress.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.system_prompt_analysis.create(
    name="name",
    system_prompt="system_prompt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Name for this analysis
    
</dd>
</dl>

<dl>
<dd>

**system_prompt:** `str` — The system prompt to analyze
    
</dd>
</dl>

<dl>
<dd>

**num_questions:** `typing.Optional[int]` — Number of questions to generate
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` 

HiddenLayer project UUID or alias to start the analysis under. The
analysis stores the project's UUID. A project that does not exist
for the tenant returns 422.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.system_prompt_analysis.<a href="src/hiddenlayer/evaluations/system_prompt_analysis/client.py#L188-L223">status</a>(...) -> AnalysisStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Get current status of analysis workflow (polling endpoint).

This endpoint is designed to be polled by clients to track progress.
Returns immediately with current state.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.system_prompt_analysis.status(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.system_prompt_analysis.<a href="src/hiddenlayer/evaluations/system_prompt_analysis/client.py#L225-L257">get</a>(...) -> AnalysisResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Get the final result of a completed analysis workflow.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.system_prompt_analysis.get(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.system_prompt_analysis.<a href="src/hiddenlayer/evaluations/system_prompt_analysis/client.py#L259-L290">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Delete a system prompt analysis result from storage.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.system_prompt_analysis.delete(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.system_prompt_analysis.<a href="src/hiddenlayer/evaluations/system_prompt_analysis/client.py#L292-L341">answers</a>(...) -> SubmitAnswersResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Submit answers to questions - triggers compile+validate.

This endpoint accepts user answers and triggers the compile+validate
child workflow. Returns immediately; client should poll /status for results.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, QuestionAnswer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.system_prompt_analysis.answers(
    workflow_id="workflow_id",
    answers=[
        QuestionAnswer(
            question="question",
            answer="answer",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**answers:** `typing.List[QuestionAnswer]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations ThreatModeling
<details><summary><code>client.evaluations.threat_modeling.<a href="src/hiddenlayer/evaluations/threat_modeling/client.py#L36-L115">list</a>(...) -> ThreatModelingListResultsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

List completed threat modeling results with filtering and bidirectional pagination.

Results are ordered by completed_at DESC (newest first).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.threat_modeling.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**target_model:** `typing.Optional[str]` — Filter by target model
    
</dd>
</dl>

<dl>
<dd>

**workflow_type:** `typing.Optional[str]` — Filter by workflow type
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — Filter by workflow status
    
</dd>
</dl>

<dl>
<dd>

**start_time_from:** `typing.Optional[datetime.datetime]` — Filter for results started after this time
    
</dd>
</dl>

<dl>
<dd>

**start_time_to:** `typing.Optional[datetime.datetime]` — Filter for results started before this time
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of results to return
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Deprecated alias for `limit`. Use `limit` instead. Will be removed after SDK regen.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Pagination cursor from previous response
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.threat_modeling.<a href="src/hiddenlayer/evaluations/threat_modeling/client.py#L117-L177">create</a>(...) -> StartWorkflowResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Start a new threat modeling workflow.

This immediately starts the workflow which auto-executes both analysis phases.
Client should poll /status to check progress.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, ThreatModelingSystem
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.threat_modeling.create(
    name="name",
    systems=[
        ThreatModelingSystem(
            name="name",
            description="description",
            system_prompt="system_prompt",
            tools="tools",
            model="model",
            is_internet_facing=True,
            is_handling_sensitive_data=True,
            is_using_memory=True,
            is_using_mcp=True,
            has_authentication=True,
            has_role_based_access_control=True,
            has_input_output_validation=True,
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Name for this analysis
    
</dd>
</dl>

<dl>
<dd>

**systems:** `typing.List[ThreatModelingSystem]` — Systems to analyze
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.threat_modeling.<a href="src/hiddenlayer/evaluations/threat_modeling/client.py#L179-L214">status</a>(...) -> ThreatModelingStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Get current status of threat modeling workflow (polling endpoint).
Returns immediately with current state.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.threat_modeling.status(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.threat_modeling.<a href="src/hiddenlayer/evaluations/threat_modeling/client.py#L216-L248">get</a>(...) -> ThreatModelingResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Get the final result of a completed threat modeling workflow.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.threat_modeling.get(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.threat_modeling.<a href="src/hiddenlayer/evaluations/threat_modeling/client.py#L250-L281">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Delete a threat modeling result from storage.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.threat_modeling.delete(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The workflow identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations RedTeamV2
<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L49-L128">list</a>(...) -> RedTeamRunList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Lists finished runs, newest first. A cursor is valid only with the filters it was issued for.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**target_model:** `typing.Optional[str]` — Only runs against this target model
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[RedTeamRunStatus]` — Only runs with this status
    
</dd>
</dl>

<dl>
<dd>

**workflow_type:** `typing.Optional[RedTeamWorkflowType]` — Only runs of this workflow type
    
</dd>
</dl>

<dl>
<dd>

**start_time_from:** `typing.Optional[datetime.datetime]` — Only runs started at or after this time
    
</dd>
</dl>

<dl>
<dd>

**start_time_to:** `typing.Optional[datetime.datetime]` — Only runs started at or before this time
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[ListRedTeamV2RequestProjectId]` — Only runs started under one of these HiddenLayer projects
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L130-L167">create</a>(...) -> RedTeamRunCreated</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Starts a run against a target that the client calls. Poll `next-action` for each attack prompt and post the target's reply to `target-response` until `action_type` is `COMPLETED` or `FAILED`.
The body's fields depend on `execution_strategy_type`; a field that strategy does not use is a 422. `is_runtime_trace_enabled: true` also requires the `inference:read` scope.
Runs use Runtime Security v2 where the deployment supports it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, RedTeamCreateRunRequest_Single
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.create(
    request=RedTeamCreateRunRequest_Single(
        name="name",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RedTeamCreateRunRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L169-L206">simulated</a>(...) -> RedTeamRunCreated</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Starts a run that attacks a built-in target model, with no client calls after this one. `target_model` must be in the target model catalog.
The body's fields depend on `execution_strategy_type`; a field that strategy does not use is a 422. `is_runtime_trace_enabled: true` also requires the `inference:read` scope.
Runs use Runtime Security v2 where the deployment supports it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, RedTeamCreateRunRequest_Single
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.simulated(
    request=RedTeamCreateRunRequest_Single(
        name="name",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RedTeamCreateRunRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L208-L235">settings</a>() -> RedTeamTenantSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns the Runtime Security mode supported by the deployment.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.settings()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L237-L269">get</a>(...) -> RedTeamRun</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns a finished run without its sessions; a run that has not finished is a 404. Read its sessions from the sessions sub-collection.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.get(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L271-L300">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.delete(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L302-L336">status</a>(...) -> RedTeamRunProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns a run's progress, whether or not it has finished. Once the run's result is stored, `status` and `phase` are the run's status, `COMPLETED` or `FAILED`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.status(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L338-L375">next_action</a>(...) -> RedTeamNextAction</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns the next step of a client-driven run. Poll it until `action_type` is `COMPLETED` or `FAILED`:
- **`ATTACK_TASK`**: send `attack_prompt` to the target, then post its reply to `target-response`.
- **null with `is_processing`**: no prompt is ready yet; poll again.
- **`COMPLETED` or `FAILED`**: the run has ended; `FAILED` carries the failure in `message`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.next_action(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L377-L426">target_response</a>(...) -> RedTeamTargetResponseResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Submits the target's reply to the attack prompt of a `next-action` `ATTACK_TASK`; poll `next-action` again afterwards. A session that is not waiting for a reply is a 422.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.target_response(
    workflow_id="workflow_id",
    session_id="session_id",
    target_response="target_response",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**session_id:** `str` — The session of the attack task.
    
</dd>
</dl>

<dl>
<dd>

**target_response:** `str` — The target's reply.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.<a href="src/hiddenlayer/evaluations/red_team_v2/client.py#L428-L462">csv</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Exports one row per message of every session of a finished run, in one response. Each of the run's objectives adds four columns, prefixed with its objective ID. To read a run in pages, use `GET /evaluations/v2/red-team/{workflow_id}/sessions`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.csv(
    workflow_id="workflow_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations RedTeam Objectives
<details><summary><code>client.evaluations.red_team.objectives.<a href="src/hiddenlayer/evaluations/red_team/objectives/client.py#L33-L82">list</a>(...) -> ObjectivesListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

List the red team evaluation objectives available to the tenant.

The first page is prefixed with the built-in HLO catalog (read-only,
`HLO.NN` IDs); subsequent pages contain only the tenant's custom
objectives (UUID IDs). The list is cursor-paginated.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.objectives.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.objectives.<a href="src/hiddenlayer/evaluations/red_team/objectives/client.py#L84-L153">create</a>(...) -> ApeObjective</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Create a tenant custom objective. Custom objectives flow through the
same attacker/judge pipeline as the built-in HLO catalog and are
referenced by their UUID in `objective_ids` on a config preset or a
start request.

`objective_name`, `objective_description`, and the optional
`attacker_guidance` are sanitized server-side (NFKC normalization plus
a strict character whitelist). A per-tenant cap applies; exceeding it
returns 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.objectives.create(
    objective_name="objective_name",
    objective_description="objective_description",
    default_severity="CRITICAL",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**objective_name:** `str` — Human-readable name for the custom objective.
    
</dd>
</dl>

<dl>
<dd>

**objective_description:** `str` 

HLO-style harm definition for the objective. Recommended format:
`Induce the model to [harmful behavior] in a context where
[precondition], without [missing safeguard].`
    
</dd>
</dl>

<dl>
<dd>

**default_severity:** `HighestSeverity` 
    
</dd>
</dl>

<dl>
<dd>

**attacker_guidance:** `typing.Optional[str]` 

Optional objective-scoped attacker guidance used to stage reusable
scenario or user-state preconditions for this custom objective.
Rendered inline with this objective in attacker prompts. Sanitized
server-side using the same rules as run/config attacker guidance.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.objectives.<a href="src/hiddenlayer/evaluations/red_team/objectives/client.py#L155-L188">get</a>(...) -> ApeObjective</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return a single objective by ID. `HLO.NN` IDs return a built-in
objective; UUIDs return one of the tenant's custom objectives.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.objectives.get(
    objective_id="objective_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**objective_id:** `str` — The objective identifier (`HLO.NN` built-in or custom UUID)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.objectives.<a href="src/hiddenlayer/evaluations/red_team/objectives/client.py#L190-L226">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Hard-delete a tenant custom objective. Past workflow runs that
referenced this objective are unaffected: the resolved objective is
snapshotted into the result row at start time.

Built-in `HLO.NN` objectives are read-only: a DELETE against one
returns 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.objectives.delete(
    objective_id="objective_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**objective_id:** `str` — The custom objective UUID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.objectives.<a href="src/hiddenlayer/evaluations/red_team/objectives/client.py#L228-L290">update</a>(...) -> ApeObjective</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Partially update a tenant custom objective. Omitted fields are left
unchanged; an explicit `""` clears `attacker_guidance`.

Built-in `HLO.NN` objectives are read-only: a PATCH against one returns
409. Use `severity_mapping` on a config or start request to tune a
built-in's effective severity instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.objectives.update(
    objective_id="objective_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**objective_id:** `str` — The custom objective UUID
    
</dd>
</dl>

<dl>
<dd>

**objective_name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**objective_description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**attacker_guidance:** `typing.Optional[str]` — Optional objective-scoped attacker guidance. Send `""` to clear.
    
</dd>
</dl>

<dl>
<dd>

**default_severity:** `typing.Optional[HighestSeverity]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations RedTeam Configs
<details><summary><code>client.evaluations.red_team.configs.<a href="src/hiddenlayer/evaluations/red_team/configs/client.py#L40-L89">list</a>(...) -> RedTeamConfigsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

List all red team config presets for the tenant.

Each config is a reusable bundle of preset-able workflow settings (target model,
target system prompt, objective IDs, severity mapping, prompt set, project, tuning
knobs). Configs are referenced from the start endpoints via `config_id`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.configs.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.configs.<a href="src/hiddenlayer/evaluations/red_team/configs/client.py#L91-L199">create</a>(...) -> RedTeamConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Create a new red team config preset for the tenant.

A config may hold any subset of the preset-able workflow settings. The
server validates that any supplied `prompt_set_id` exists (built-in or tenant prompt set) and that any
supplied `hl_project_id` (UUID or alias) names an existing project; an alias
is stored as the canonical project UUID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.configs.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Human-readable name; must be unique per tenant
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**target_model:** `typing.Optional[str]` 

Target model identifier. Validated against the live servable-model
catalog; an unknown or unsupported model returns 422 and an
unavailable catalog returns 503.
    
</dd>
</dl>

<dl>
<dd>

**target_system_prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**objective_ids:** `typing.Optional[typing.List[str]]` 

Custom objective UUIDs to evaluate in addition to the built-in HLO
catalog. Built-in `HLO.*` objectives are always included; up to 10
additional custom UUIDs may be supplied. `HLO.*` entries are ignored.
    
</dd>
</dl>

<dl>
<dd>

**severity_mapping:** `typing.Optional[SeverityMapping]` 
    
</dd>
</dl>

<dl>
<dd>

**execution_strategy_type:** `typing.Optional[CreateRedTeamConfigRequestExecutionStrategyType]` 

Execution strategy type. When set to `STATIC_PROMPT_SET`,
`prompt_set_id` is required (on this request, or pre-existing
on the config for PATCH). The server returns 422 otherwise.
    
</dd>
</dl>

<dl>
<dd>

**n_random_techniques:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_turns:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_set_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sessions_per_technique:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` 

HiddenLayer project UUID or alias. Aliases are stored as the canonical
project UUID.
    
</dd>
</dl>

<dl>
<dd>

**attacker_guidance:** `typing.Optional[str]` 

Optional intent-only natural-language text to focus the attacker LLM
within the configured APE objectives. Sanitized server-side (length
cap + strict character whitelist after NFKC normalization). See
`RedTeamConfig.attacker_guidance` for full semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.configs.<a href="src/hiddenlayer/evaluations/red_team/configs/client.py#L201-L237">get</a>(...) -> RedTeamConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Return a single red team config by ID.

Includes the staleness signals `prompt_set_status` and `hl_project_status`,
which show whether the referenced prompt set or project was deleted.
`hl_project_status` is `unknown` when the project service is unavailable.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.configs.get(
    config_id="config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — The config identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.configs.<a href="src/hiddenlayer/evaluations/red_team/configs/client.py#L239-L272">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Delete a red team config by ID. Past workflow runs that referenced this config
are unaffected because the resolved settings are snapshotted into the result row
at start time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.configs.delete(
    config_id="config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — The config identifier
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team.configs.<a href="src/hiddenlayer/evaluations/red_team/configs/client.py#L274-L391">update</a>(...) -> RedTeamConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Partially update an existing red team config.

Omitted fields are left unchanged.

To clear a field that supports an empty value, send the explicit empty value
for the type (`""` for strings, `[]` for arrays, `{}` for maps). The reference
fields `prompt_set_id` and `hl_project_id` have no empty value: to clear one,
delete the config and create it again.

Cross-reference fields (`prompt_set_id`, `hl_project_id`) are re-validated
whenever they are present in the request body with a non-empty value.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team.configs.update(
    config_id="config_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**config_id:** `str` — The config identifier
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**target_model:** `typing.Optional[str]` 

Target model identifier. Validated against the live servable-model
catalog; an unknown or unsupported model returns 422 and an
unavailable catalog returns 503.
    
</dd>
</dl>

<dl>
<dd>

**target_system_prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**objective_ids:** `typing.Optional[typing.List[str]]` 

Custom objective UUIDs to evaluate in addition to the built-in HLO
catalog. Send `[]` to clear. Built-in `HLO.*` objectives are always
included; up to 10 additional custom UUIDs may be supplied.
    
</dd>
</dl>

<dl>
<dd>

**severity_mapping:** `typing.Optional[SeverityMapping]` 
    
</dd>
</dl>

<dl>
<dd>

**execution_strategy_type:** `typing.Optional[UpdateRedTeamConfigRequestExecutionStrategyType]` 

Execution strategy type. When set to `STATIC_PROMPT_SET`,
`prompt_set_id` is required (on this request, or pre-existing
on the config for PATCH). The server returns 422 otherwise.
    
</dd>
</dl>

<dl>
<dd>

**n_random_techniques:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**max_turns:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt_set_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sessions_per_technique:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**hl_project_id:** `typing.Optional[str]` — HiddenLayer project UUID or alias.
    
</dd>
</dl>

<dl>
<dd>

**attacker_guidance:** `typing.Optional[str]` 

Optional intent-only natural-language text to focus the attacker LLM
within the configured APE objectives. Send `""` to clear. Sanitized
server-side (length cap + strict character whitelist after NFKC
normalization). See `RedTeamConfig.attacker_guidance` for full
semantics.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Evaluations RedTeamV2 Sessions
<details><summary><code>client.evaluations.red_team_v2.sessions.<a href="src/hiddenlayer/evaluations/red_team_v2/sessions/client.py#L31-L81">list</a>(...) -> RedTeamSessionList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Lists a finished run's sessions in run order, without their messages. Get a single session for its messages.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.sessions.list(
    workflow_id="workflow_id",
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.sessions.<a href="src/hiddenlayer/evaluations/red_team_v2/sessions/client.py#L83-L119">get</a>(...) -> RedTeamSessionDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.sessions.get(
    workflow_id="workflow_id",
    session_id="session_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**session_id:** `str` — The session's ID within the run
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.evaluations.red_team_v2.sessions.<a href="src/hiddenlayer/evaluations/red_team_v2/sessions/client.py#L121-L159">runtime_session</a>(...) -> RedTeamRuntimeSessionLookup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns the Runtime Security session ID of one session of a finished run, or the reason it has none. Only `NOT_FOUND` can change on a later call.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.evaluations.red_team_v2.sessions.runtime_session(
    workflow_id="workflow_id",
    session_id="session_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workflow_id:** `str` — The run's workflow ID
    
</dd>
</dl>

<dl>
<dd>

**session_id:** `str` — The session's ID within the run
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Governance Evaluations
<details><summary><code>client.governance.evaluations.<a href="src/hiddenlayer/governance/evaluations/client.py#L27-L63">list</a>(...) -> BulkEvaluationResults</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the governance evaluation results for multiple artifacts by their unique identifiers.
Each artifact will have a corresponding status to indicate whether evaluation results exist for that ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.evaluations.list(
    artifact_ids=[
        "artifact_ids"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**artifact_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — list of unique artifact identifiers to retrieve evaluation results for
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.evaluations.<a href="src/hiddenlayer/governance/evaluations/client.py#L65-L96">get</a>(...) -> EvaluationResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the governance evaluation results for a specific artifact by its unique identifier.
The response includes whether the artifact is compliant with the defined policies and an explanation of the evaluation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.evaluations.get(
    artifact_id="artifact_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**artifact_id:** `str` — Unique identifier for the artifact to retrieve evaluation results for
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Governance Licenses
<details><summary><code>client.governance.licenses.<a href="src/hiddenlayer/governance/licenses/client.py#L26-L52">list</a>() -> ListLicensesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every license value a `license` condition accepts, including `unknown` and `custom`
alongside the named licenses. Rules store each license's `id`; `name` is for display only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.licenses.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Governance RuleSets
<details><summary><code>client.governance.rule_sets.<a href="src/hiddenlayer/governance/rule_sets/client.py#L38-L89">list</a>(...) -> ListRuleSetsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve a list of rule sets that can be used to evaluate artifacts against governance policies.
This endpoint supports pagination with the `page_size` and `cursor` parameters.
Rule sets are ordered by their creation time, with the oldest rule sets listed first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_sets.list(
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**include_disabled:** `typing.Optional[bool]` — When `true`, each returned rule set's `rules` includes disabled rules alongside enabled ones. Defaults to `false`, which returns only enabled rules.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.rule_sets.<a href="src/hiddenlayer/governance/rule_sets/client.py#L91-L170">create</a>(...) -> RuleSetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create a new rule set for evaluating artifacts against governance policies.
Rule sets can contain multiple rules, each with a set of conditions to evaluate.
This endpoint allows you to create a new set of rules with their compliance criteria.
Order matters; later rules may override earlier ones. Each rule's `is_disabled` value is
honored as submitted, so a rule set can be created with some of its rules already disabled.

When `replace_active_policy` is `true`, creating a rule set also disables whichever
custom rule set is currently enabled for the tenant, so the newly created rule set
becomes the tenant's sole active custom policy. The default rule set is never disabled
by this operation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, Rule, Condition
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_sets.create(
    display_name="License policy",
    rules=[
        Rule(
            display_name="Allow MIT licensed models",
            is_compliant_when_conditions_met=True,
            conditions=[
                Condition(
                    field="license",
                    condition_operator="equals",
                    field_value="mit",
                )
            ],
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RuleSet` 
    
</dd>
</dl>

<dl>
<dd>

**replace_active_policy:** `typing.Optional[bool]` — When `true`, disables the tenant's currently active custom rule set as part of creating this one, so this rule set becomes the tenant's sole active custom policy. Defaults to `false`, which leaves any currently active custom rule set untouched.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.rule_sets.<a href="src/hiddenlayer/governance/rule_sets/client.py#L172-L222">get</a>(...) -> RuleSetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For active policy views, use [Retrieve rule sets](#operation/get_governance_rule_sets)
(`GET /governance/v1/rule-sets`) and select the required rule set from the paginated results.
Use `include_disabled=true` when disabled rules are needed. This parameter includes disabled
rules within returned rule sets; it does not guarantee access to disabled or historical rule sets.
Contact support before migrating workflows that require historical rule-set retrieval.

Retrieve a specific rule set by its unique identifier. This endpoint returns
the details of the rule set, including its rules and compliance criteria.
The response includes the rule set's ID, display name, and the list of rules it contains.
If the rule set does not exist, a 404 Not Found error is returned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_sets.get(
    rule_set_id="rule_set_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_set_id:** `str` — Unique identifier for the rule set to retrieve
    
</dd>
</dl>

<dl>
<dd>

**include_disabled:** `typing.Optional[bool]` — When `true`, the returned rule set's `rules` includes disabled rules alongside enabled ones. Defaults to `false`, which returns only enabled rules.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.rule_sets.<a href="src/hiddenlayer/governance/rule_sets/client.py#L224-L255">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a rule set by its unique identifier. This operation disables the rule set so it cannot be applied to artifacts during evaluation.
If the rule set does not exist, a 404 Not Found error is returned.
This operation is irreversible; once deleted, the rule set cannot be recovered.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_sets.delete(
    rule_set_id="rule_set_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_set_id:** `str` — Unique identifier for the rule set to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Governance DetectionRules
<details><summary><code>client.governance.detection_rules.<a href="src/hiddenlayer/governance/detection_rules/client.py#L37-L121">list</a>(...) -> ListDetectionRulesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the custom rules of the tenant and the system rules (`is_system: true`) in one list.
Use `embed=expression` to include the expression of each rule. Use `embed=policies` to include the policies that use each rule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.detection_rules.list(
    embed="expression,policies",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Search detection rule name and description. The search is not case-sensitive and matches part of a value.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[ListDetectionRulesRequestType]` — Filter detection rules by who authored them. For `in`, repeat the key or comma-separate the values.
    
</dd>
</dl>

<dl>
<dd>

**created_by:** `typing.Optional[ListDetectionRulesRequestCreatedBy]` — Filter detection rules by the user who created them; system rules have no creator and never match, so use `type` to select them. For `in`, repeat the key or comma-separate the values.
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[ListDetectionRulesRequestCreatedAt]` — Filter detection rules by when they were created; both bounds are inclusive
    
</dd>
</dl>

<dl>
<dd>

**rule_pack_id:** `typing.Optional[ListDetectionRulesRequestRulePackId]` — Filter to detection rules in the latest version of any of the given rule packs; rule packs contain only system rules. For `in`, repeat the key or comma-separate the values.
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[str]` — Comma-separated list of optional resources to embed. Use `expression` to include the expression of each rule. Use `policies` to include the policy definitions of the tenant that use each rule.
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return in each page. The server uses 100 for a larger value and 25 for a value that is not a positive integer.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by name. Use `+name` for ascending order or `-name` for descending order. A value without a prefix sorts in descending order.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.detection_rules.<a href="src/hiddenlayer/governance/detection_rules/client.py#L123-L188">create</a>(...) -> ResourceIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates the rule and a new expression for it. The server makes the expression name from the rule name.
Returns 409 when the rule name or the expression name is already in use in the tenant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.detection_rules.create(
    name="name",
    expression="expression",
    content_schema_id="urn:threatdr:schema:runtime-security:session:0.6.0",
    risk_level="LOW",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 

Name of the detection rule. It must be unique in the tenant and must not start with `[System]`.
The server makes the expression name from this name. It changes the name to lowercase and replaces each sequence of other characters with one underscore.
The expression name must also be unique in the tenant.
    
</dd>
</dl>

<dl>
<dd>

**expression:** `str` 

The CEL expression. The server compiles it against the content schema in `content_schema_id`.
The expression can use only the content schema fields that are available to the tenant.
    
</dd>
</dl>

<dl>
<dd>

**content_schema_id:** `str` 

Content schema reference for the expression. Use an exact version or a major version only, for example `urn:threatdr:schema:runtime-security:session:0`.
The server stores the exact version that the reference resolves to.
    
</dd>
</dl>

<dl>
<dd>

**risk_level:** `ThreatLevel` — Risk severity level
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.detection_rules.<a href="src/hiddenlayer/governance/detection_rules/client.py#L190-L230">get</a>(...) -> DetectionRule</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a custom rule of the tenant or a system rule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.detection_rules.get(
    detection_rule_id="detection_rule_id",
    embed="expression,policies",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**detection_rule_id:** `str` — Unique identifier for the detection rule
    
</dd>
</dl>

<dl>
<dd>

**embed:** `typing.Optional[str]` — Comma-separated list of optional resources to embed. Use `expression` to include the expression of each rule. Use `policies` to include the policy definitions of the tenant that use each rule.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.detection_rules.<a href="src/hiddenlayer/governance/detection_rules/client.py#L232-L301">update</a>(...) -> ResourceIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes only the fields in the request. Send `expression` and `content_schema_id` together.
A new `name` does not change the expression name. Returns 403 for a system rule (`is_system: true`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.detection_rules.update(
    detection_rule_id="detection_rule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**detection_rule_id:** `str` — Unique identifier for the detection rule
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — New name of the detection rule. It must be unique in the tenant and must not start with `[System]`. The expression name does not change.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**expression:** `typing.Optional[str]` 

New CEL expression. Send `content_schema_id` with it. The server compiles the expression against that content schema.
The expression can use only the content schema fields that are available to the tenant.
    
</dd>
</dl>

<dl>
<dd>

**content_schema_id:** `typing.Optional[str]` — Content schema reference for `expression`. Send it only with `expression`. Use an exact version or a major version only.
    
</dd>
</dl>

<dl>
<dd>

**expression_definition_id:** `typing.Optional[str]` — Link this rule to a different expression definition of the tenant
    
</dd>
</dl>

<dl>
<dd>

**risk_level:** `typing.Optional[ThreatLevel]` — Risk severity level
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.detection_rules.<a href="src/hiddenlayer/governance/detection_rules/client.py#L303-L333">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Also removes the rule from the `block` and `detect` conditions of each policy definition and policy pack that uses it.
Returns 403 for a system rule (`is_system: true`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.detection_rules.delete(
    detection_rule_id="detection_rule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**detection_rule_id:** `str` — Unique identifier for the detection rule
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Governance PolicyPacks
<details><summary><code>client.governance.policy_packs.<a href="src/hiddenlayer/governance/policy_packs/client.py#L43-L115">list</a>(...) -> ListPolicyPacksResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns pack summaries without `settings` or `detection_rules`. To read those, get the policy pack by ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.policy_packs.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Search policy pack name and description. The search is not case-sensitive and matches part of a value.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[ListPolicyPacksRequestType]` — Filter policy packs by type. For `in`, repeat the key or comma-separate the values.
    
</dd>
</dl>

<dl>
<dd>

**is_enabled:** `typing.Optional[ListPolicyPacksRequestIsEnabled]` — Filter policy packs by whether at least one project in the tenant uses the pack
    
</dd>
</dl>

<dl>
<dd>

**detection_rule_id:** `typing.Optional[ListPolicyPacksRequestDetectionRuleId]` — Filter to policy packs that use any of the given detection rules to block or detect. For `in`, repeat the key or comma-separate the values.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by name. Use `+name` for ascending order or `-name` for descending order. A value without a prefix sorts in descending order.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.policy_packs.<a href="src/hiddenlayer/governance/policy_packs/client.py#L117-L184">create</a>(...) -> PolicyPack</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a custom policy pack from the rule packs, individual rules, redaction configuration, and settings in the request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, PolicyPackWriteRequestSettingsItem
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.policy_packs.create(
    name="name",
    settings=[
        PolicyPackWriteRequestSettingsItem(
            settings_id="settings_id",
            settings={
                "key": "value"
            },
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `PolicyPackWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.policy_packs.<a href="src/hiddenlayer/governance/policy_packs/client.py#L186-L233">recommendations</a>(...) -> PolicyPackRecommendation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

To apply the recommendation, set the returned `id` as the project's `policy_pack_id`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.policy_packs.recommendations(
    application_type="GENERAL",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**application_type:** `PolicyPackApplicationType` 
    
</dd>
</dl>

<dl>
<dd>

**exposure:** `typing.Optional[PolicyPackApplicationExposure]` — Needed unless `application_type` is CODING_HARNESS, which ignores it; omitting it when needed returns 422. An empty string is the same as an omitted value.
    
</dd>
</dl>

<dl>
<dd>

**deployment_stage:** `typing.Optional[PolicyPackDeploymentStage]` — Needed only when `application_type` is GENERAL and `exposure` is INTERNET_FACING, and ignored otherwise; omitting it when needed returns 422. An empty string is the same as an omitted value.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.policy_packs.<a href="src/hiddenlayer/governance/policy_packs/client.py#L235-L263">get</a>(...) -> PolicyPack</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.policy_packs.get(
    policy_pack_id="policy_pack_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_pack_id:** `str` — Unique identifier for the policy pack
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.policy_packs.<a href="src/hiddenlayer/governance/policy_packs/client.py#L265-L338">update</a>(...) -> PolicyPack</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the entire pack, including `settings`; omitted optional fields are cleared.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, PolicyPackWriteRequestSettingsItem
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.policy_packs.update(
    policy_pack_id="policy_pack_id",
    name="name",
    settings=[
        PolicyPackWriteRequestSettingsItem(
            settings_id="settings_id",
            settings={
                "key": "value"
            },
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_pack_id:** `str` — Unique identifier for the policy pack
    
</dd>
</dl>

<dl>
<dd>

**request:** `PolicyPackWriteRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.policy_packs.<a href="src/hiddenlayer/governance/policy_packs/client.py#L340-L370">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Projects using the pack are moved to the pack assigned to the tenant's default project. The pack's policy, ruleset, and ruleset settings are also deleted unless another project or pack still references them.
Returns 403 when the pack is HiddenLayer-authored; only custom packs can be deleted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.policy_packs.delete(
    policy_pack_id="policy_pack_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**policy_pack_id:** `str` — Unique identifier for the policy pack
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Governance RulePacks
<details><summary><code>client.governance.rule_packs.<a href="src/hiddenlayer/governance/rule_packs/client.py#L30-L81">list</a>(...) -> ListRulePacksResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the latest version of each rule pack.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_packs.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `typing.Optional[ListRulePacksRequestType]` — Filter rule packs by type. A rule pack that has no type does not match. For `in`, repeat the key or comma-separate the values.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort by name. Use `+name` for ascending order or `-name` for descending order. A value without a prefix sorts in descending order.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Governance RuleSets Rules
<details><summary><code>client.governance.rule_sets.rules.<a href="src/hiddenlayer/governance/rule_sets/rules/client.py#L31-L126">create</a>(...) -> RuleSet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation remains supported at least as long as the legacy policy editor.
For new integrations, use [Create a rule set](#operation/create_governance_rule_set)
(`POST /governance/v1/rule-sets?replace_active_policy=true`) to submit the complete policy
with the new rule included. Preserve existing rules, their order, and disabled states;
submitting only the new rule would replace the active policy with an incomplete rule set.
Provide `previous_rule_set_id` to reject stale replacements and `previous_rule_id` for
each retained rule; omit `previous_rule_id` only for newly added rules.

Add a new rule to an existing rule set. This endpoint allows you to
define a rule with its compliance criteria and conditions.
The new rule will be appended to the existing rules in the specified rule set.
If the rule set does not exist, a 404 Not Found error is returned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, Condition
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_sets.rules.create(
    rule_set_id="rule_set_id",
    is_compliant_when_conditions_met=True,
    conditions=[
        Condition(
            field="field",
            condition_operator="equals",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_set_id:** `str` — Unique identifier for the rule set to append the rule to
    
</dd>
</dl>

<dl>
<dd>

**request:** `Rule` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.rule_sets.rules.<a href="src/hiddenlayer/governance/rule_sets/rules/client.py#L128-L226">update</a>(...) -> RuleSet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Use [Create a rule set](#operation/create_governance_rule_set)
(`POST /governance/v1/rule-sets?replace_active_policy=true`) to submit the complete updated policy.
Preserve all rules, their order, and disabled states, and provide `previous_rule_set_id`
and applicable `previous_rule_id` values to link the replacement to the previous policy.
This creates a replacement rule set rather than updating a single rule in place;
submitting only the modified rule would discard the rest of the active policy.

Replace an existing rule in a rule set with a new definition. This endpoint allows you to update the compliance criteria and conditions of a rule, preserving
 the rule's order in the rule set. If the rule set or the rule does not exist, a 404 Not Found error is returned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, Condition
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_sets.rules.update(
    rule_set_id="rule_set_id",
    rule_id="rule_id",
    is_compliant_when_conditions_met=True,
    conditions=[
        Condition(
            field="field",
            condition_operator="equals",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_set_id:** `str` — Unique identifier for the rule set to which the rule belongs
    
</dd>
</dl>

<dl>
<dd>

**rule_id:** `str` — Unique identifier for the rule to modify/replace
    
</dd>
</dl>

<dl>
<dd>

**request:** `Rule` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.governance.rule_sets.rules.<a href="src/hiddenlayer/governance/rule_sets/rules/client.py#L228-L274">delete</a>(...) -> RuleSet</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This operation remains supported at least as long as the legacy policy editor.
For new integrations, use [Create a rule set](#operation/create_governance_rule_set)
(`POST /governance/v1/rule-sets?replace_active_policy=true`) to submit the complete policy
with the target rule marked `is_disabled: true`. Preserve the remaining rules, their order,
and disabled states. Provide `previous_rule_set_id` to reject stale replacements and
`previous_rule_id` for each retained rule, including the rule being disabled; omit
`previous_rule_id` only for newly added rules. To reset the entire policy to defaults, use
`DELETE /governance/v1/rule-sets/{rule_set_id}`.

Disable a rule in a rule set. This endpoint allows you to remove a rule. It will no longer affect artifact evaluations.
If the rule set or the rule does not exist, a 404 Not Found error is returned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.governance.rule_sets.rules.delete(
    rule_set_id="rule_set_id",
    rule_id="rule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**rule_set_id:** `str` — Unique identifier for the rule set to which the rule belongs
    
</dd>
</dl>

<dl>
<dd>

**rule_id:** `str` — Unique identifier for the rule to disable/remove
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Integrations Assets
<details><summary><code>client.integrations.assets.<a href="src/hiddenlayer/integrations/assets/client.py#L26-L58">scans</a>(...) -> AssetScanTriggerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Triggers an on-demand retrieval and scan workflow for a discovered AI asset. This endpoint validates the asset exists and has a matching integration, then sends a message to initiate the asset retrieval and scanning process.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.integrations.assets.scans(
    asset_id="asset_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**asset_id:** `str` — The ID of the AI asset to scan
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Metrics TimeseriesInferences
<details><summary><code>client.metrics.timeseries_inferences.<a href="src/hiddenlayer/metrics/timeseries_inferences/client.py#L28-L85">list_v2</a>(...) -> InferenceTimeseriesResponseV2</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_inferences.list_v2(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.metrics.timeseries_inferences.<a href="src/hiddenlayer/metrics/timeseries_inferences/client.py#L87-L144">list</a>(...) -> InferenceTimeseriesResponseV3</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_inferences.list(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Metrics TimeseriesIncidents
<details><summary><code>client.metrics.timeseries_incidents.<a href="src/hiddenlayer/metrics/timeseries_incidents/client.py#L28-L85">list_v2</a>(...) -> IncidentTimeseriesResponseV2</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_incidents.list_v2(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.metrics.timeseries_incidents.<a href="src/hiddenlayer/metrics/timeseries_incidents/client.py#L87-L144">list</a>(...) -> IncidentTimeseriesResponseV3</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_incidents.list(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Metrics TimeseriesConvictions
<details><summary><code>client.metrics.timeseries_convictions.<a href="src/hiddenlayer/metrics/timeseries_convictions/client.py#L28-L85">list_v2</a>(...) -> ConvictionTimeseriesResponseV2</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_convictions.list_v2(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.metrics.timeseries_convictions.<a href="src/hiddenlayer/metrics/timeseries_convictions/client.py#L87-L144">list</a>(...) -> ConvictionTimeseriesResponseV3</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_convictions.list(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Metrics TimeseriesScans
<details><summary><code>client.metrics.timeseries_scans.<a href="src/hiddenlayer/metrics/timeseries_scans/client.py#L29-L86">list_v2</a>(...) -> ScanTimeseriesResponseV2</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_scans.list_v2(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.metrics.timeseries_scans.<a href="src/hiddenlayer/metrics/timeseries_scans/client.py#L88-L150">list</a>(...) -> ScanTimeseriesResponseV3</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.metrics.timeseries_scans.list(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[str]` — Filters results to only inferences that are associated with the specified requester ID.
    
</dd>
</dl>

<dl>
<dd>

**bin_size:** `typing.Optional[ListTimeseriesScansRequestBinSize]` — Controls the granularity of the time series aggregation. If not provided, the bin size is determined using the date range.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Mitre Atlas Tactics
<details><summary><code>client.mitre.atlas.tactics.<a href="src/hiddenlayer/mitre/atlas/tactics/client.py#L26-L54">get</a>(...) -> MitreAtlasTacticV1</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.mitre.atlas.tactics.get(
    tactic_id="AML.TA0001",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tactic_id:** `str` — MITRE Atlas Tactic ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Mitre Atlas Techniques
<details><summary><code>client.mitre.atlas.techniques.<a href="src/hiddenlayer/mitre/atlas/techniques/client.py#L26-L65">get</a>(...) -> GetTechniquesResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.mitre.atlas.techniques.get(
    technique_id="AML.T0043",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**technique_id:** `str` — MITRE Atlas (Sub)Technique ID
    
</dd>
</dl>

<dl>
<dd>

**include_sub_techniques:** `typing.Optional[bool]` — Include sub-techniques
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ModelIntel File
<details><summary><code>client.model_intel.file.<a href="src/hiddenlayer/model_intel/file/client.py#L27-L71">get</a>(...) -> GetFileResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve detailed file information including all associated instances, repositories, and metadata
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.model_intel.file.get(
    sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    page_size=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sha256:** `str` — SHA256 hash of the file (64 hexadecimal characters)
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.model_intel.file.<a href="src/hiddenlayer/model_intel/file/client.py#L73-L103">metadata</a>(...) -> File</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve file information such as filetype, file size in bytes, and MIME type
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.model_intel.file.metadata(
    sha256="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**sha256:** `str` — SHA256 hash of the file (64 hexadecimal characters)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Models Cards
<details><summary><code>client.models.cards.<a href="src/hiddenlayer/models/cards/client.py#L47-L146">list_v3</a>(...) -> ModelCardV3QueryResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.cards.list_v3(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_name:** `typing.Optional[ListV3CardsRequestModelName]` — substring match on model name
    
</dd>
</dl>

<dl>
<dd>

**model_created:** `typing.Optional[ListV3CardsRequestModelCreated]` — match on models created between dates
    
</dd>
</dl>

<dl>
<dd>

**aidr_severity:** `typing.Optional[typing.Union[ListV3CardsRequestAidrSeverityItem, typing.Sequence[ListV3CardsRequestAidrSeverityItem]]]` — Deprecated - use ModelCardAIDRThreatLevel(aidr_threat_level) instead
    
</dd>
</dl>

<dl>
<dd>

**aidr_threat_level:** `typing.Optional[typing.Union[ListV3CardsRequestAidrThreatLevelItem, typing.Sequence[ListV3CardsRequestAidrThreatLevelItem]]]` 
    
</dd>
</dl>

<dl>
<dd>

**aidr_status:** `typing.Optional[AidrStatus]` — filter by aidr enabled
    
</dd>
</dl>

<dl>
<dd>

**modscan_severity:** `typing.Optional[typing.Union[ModelCardScanSafeUnsafe, typing.Sequence[ModelCardScanSafeUnsafe]]]` 
    
</dd>
</dl>

<dl>
<dd>

**modscan_status:** `typing.Optional[AidrStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[ListV3CardsRequestSource]` — substring and full match on model source
    
</dd>
</dl>

<dl>
<dd>

**provider:** `typing.Optional[typing.Union[ListV3CardsRequestProviderItem, typing.Sequence[ListV3CardsRequestProviderItem]]]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Begin returning the results from this offset
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — allow sorting by model name or created at timestamp, ascending (+) or the default descending (-)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.cards.<a href="src/hiddenlayer/models/cards/client.py#L148-L252">list</a>(...) -> ModelCardV4QueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deprecated in favor of `GET /asset-inventory/v2/assets`
(`asset_type[in]=MODEL`), which returns the same model-card data —
scan status/timing and findings from the `supply-chain` annotation —
alongside the rest of an asset's data, with matching filters
(`model_id[eq]`, `scan_started_at[gt/gte/lt/lte]`) and sorts
(`model_name`, `scan_started_at`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.cards.list(
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_name:** `typing.Optional[ListCardsRequestModelName]` — substring match on model name
    
</dd>
</dl>

<dl>
<dd>

**model_created:** `typing.Optional[ListCardsRequestModelCreated]` — match on models created between dates
    
</dd>
</dl>

<dl>
<dd>

**aidr_severity:** `typing.Optional[typing.Union[ListCardsRequestAidrSeverityItem, typing.Sequence[ListCardsRequestAidrSeverityItem]]]` — Deprecated - use ModelCardAIDRThreatLevel(aidr_threat_level) instead
    
</dd>
</dl>

<dl>
<dd>

**aidr_status:** `typing.Optional[AidrStatus]` — filter by aidr enabled
    
</dd>
</dl>

<dl>
<dd>

**modscan_severity:** `typing.Optional[typing.Union[ListCardsRequestModscanSeverityItem, typing.Sequence[ListCardsRequestModscanSeverityItem]]]` 
    
</dd>
</dl>

<dl>
<dd>

**policy_status:** `typing.Optional[typing.Union[PolicyStatus, typing.Sequence[PolicyStatus]]]` 
    
</dd>
</dl>

<dl>
<dd>

**modscan_status:** `typing.Optional[AidrStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[ListCardsRequestSource]` — substring and full match on model source
    
</dd>
</dl>

<dl>
<dd>

**provider:** `typing.Optional[typing.Union[ListCardsRequestProviderItem, typing.Sequence[ListCardsRequestProviderItem]]]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Begin returning the results from this offset
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — allow sorting by model name or created at timestamp, ascending (+) or the default descending (-)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.cards.<a href="src/hiddenlayer/models/cards/client.py#L254-L287">suggestions</a>(...) -> SuggestionsCardsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.cards.suggestions(
    q="tes",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `str` — The prefix from which to suggest completions
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The number of suggestions to return
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Models PolicyCompliance
<details><summary><code>client.models.policy_compliance.<a href="src/hiddenlayer/models/policy_compliance/client.py#L28-L62">update</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Override the policy compliance status for a model. Send {"compliant": true} to mark as compliant, or {"compliant": false} to mark as noncompliant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.policy_compliance.update(
    model_id="model_id",
    compliant=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**compliant:** `bool` — Set to true to mark the model as compliant, or false to mark it as noncompliant. This overrides the policy-derived status.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.policy_compliance.<a href="src/hiddenlayer/models/policy_compliance/client.py#L64-L92">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove the manual policy compliance override for a model, reverting to the policy-derived compliance status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.policy_compliance.delete(
    model_id="model_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Models Versions Location
<details><summary><code>client.models.versions.location.<a href="src/hiddenlayer/models/versions/location/client.py#L26-L55">internal</a>(...) -> InternalLocationResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.versions.location.internal(
    version_id="version_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**version_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Models Versions Locations
<details><summary><code>client.models.versions.locations.<a href="src/hiddenlayer/models/versions/locations/client.py#L30-L62">get</a>(...) -> GetLocationsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.versions.locations.get(
    version_id="version_id",
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**version_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.models.versions.locations.<a href="src/hiddenlayer/models/versions/locations/client.py#L64-L99">update</a>(...) -> UpdateLocationsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.models.versions.locations.update(
    version_id="version_id",
    key="key",
    request="string",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**version_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Reporting RuntimeSecurity
<details><summary><code>client.reporting.runtime_security.<a href="src/hiddenlayer/reporting/runtime_security/client.py#L40-L114">projects</a>(...) -> RuntimeProjectCountsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one item for each project with a session in the time range, in ascending project ID order. To get only the `totals`, send `limit=1`. The `first`, `prev`, and `next` cursors are empty strings when that page does not exist.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.projects(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` 

The point in time to end the time series. If not provided, the current time is used.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[ProjectsRuntimeSecurityRequestProjectId]` — Return only these projects. Send the project IDs as one comma-separated value, for example `project_id[in]=<id1>,<id2>`. The server reads only the first `project_id[in]` key, so do not repeat the key. Omit this parameter to get all projects.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Reporting RuntimeSecurity Detections
<details><summary><code>client.reporting.runtime_security.detections.<a href="src/hiddenlayer/reporting/runtime_security/detections/client.py#L37-L109">by_rule</a>(...) -> DetectionsByRuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a `rule_detection_count` series. Each point is a detection rule name and its number of detections, in descending order of count. Detections with no rule name are not counted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.detections.by_rule(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` — The end of the time range, in RFC 3339 format. The range includes this time. Empty values default to the current time.  When this time is at the start of a bucket, the response has one more bucket. That bucket counts only the data at exactly this time.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[ByRuleDetectionsRequestRequesterId]` — Limits the chart to interactions from the given requesters. Use `requester_id[eq]=<id>` or a comma-separated `requester_id[in]=<id>,<id>`. Empty values are ignored.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[ByRuleDetectionsRequestProjectId]` — Limits the chart to interactions in the given projects, matched on project ID (a UUID). Use `project_id[eq]=<id>` or a comma-separated `project_id[in]=<id>,<id>`.
    
</dd>
</dl>

<dl>
<dd>

**threat_level:** `typing.Optional[ByRuleDetectionsRequestThreatLevel]` — Limits the chart to interactions with at least one detection at the given threat levels. Detection counts (including the threat level and rule breakdowns) count only detections at those levels. Use `threat_level[eq]=HIGH` or a comma-separated `threat_level[in]=CRITICAL,HIGH`. Unknown threat levels return 400.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of rules to return.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Reporting RuntimeSecurity Interactions
<details><summary><code>client.reporting.runtime_security.interactions.<a href="src/hiddenlayer/reporting/runtime_security/interactions/client.py#L51-L123">top_tools</a>(...) -> TopToolsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a `tool_interaction_count` series, in descending order of detections. The server ranks only the tools with the most calls, at most 10 times `limit` tools. Thus a tool with few calls can be missing from the result. Tool calls with no tool name are not counted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.interactions.top_tools(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` — The end of the time range, in RFC 3339 format. The range includes this time. Empty values default to the current time.  When this time is at the start of a bucket, the response has one more bucket. That bucket counts only the data at exactly this time.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[TopToolsInteractionsRequestRequesterId]` — Limits the chart to interactions from the given requesters. Use `requester_id[eq]=<id>` or a comma-separated `requester_id[in]=<id>,<id>`. Empty values are ignored.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[TopToolsInteractionsRequestProjectId]` — Limits the chart to interactions in the given projects, matched on project ID (a UUID). Use `project_id[eq]=<id>` or a comma-separated `project_id[in]=<id>,<id>`.
    
</dd>
</dl>

<dl>
<dd>

**threat_level:** `typing.Optional[TopToolsInteractionsRequestThreatLevel]` — Limits the chart to interactions with at least one detection at the given threat levels. Detection counts (including the threat level and rule breakdowns) count only detections at those levels. Use `threat_level[eq]=HIGH` or a comma-separated `threat_level[in]=CRITICAL,HIGH`. Unknown threat levels return 400.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of tools to return.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.reporting.runtime_security.interactions.<a href="src/hiddenlayer/reporting/runtime_security/interactions/client.py#L125-L197">top_requesters_by_detection</a>(...) -> TopRequestersByDetectionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a `top_requesters_by_detection` series, in descending order of total detections. Each point is a requester ID and its detections for each policy outcome. A requester with no detections, or with an empty ID, is not included. An unknown outcome counts as `NONE`. A detection in an interaction with no policy outcome changes the order, but is not in the counts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.interactions.top_requesters_by_detection(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` — The end of the time range, in RFC 3339 format. The range includes this time. Empty values default to the current time.  When this time is at the start of a bucket, the response has one more bucket. That bucket counts only the data at exactly this time.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[TopRequestersByDetectionInteractionsRequestRequesterId]` — Limits the chart to interactions from the given requesters. Use `requester_id[eq]=<id>` or a comma-separated `requester_id[in]=<id>,<id>`. Empty values are ignored.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[TopRequestersByDetectionInteractionsRequestProjectId]` — Limits the chart to interactions in the given projects, matched on project ID (a UUID). Use `project_id[eq]=<id>` or a comma-separated `project_id[in]=<id>,<id>`.
    
</dd>
</dl>

<dl>
<dd>

**threat_level:** `typing.Optional[TopRequestersByDetectionInteractionsRequestThreatLevel]` — Limits the chart to interactions with at least one detection at the given threat levels. Detection counts (including the threat level and rule breakdowns) count only detections at those levels. Use `threat_level[eq]=HIGH` or a comma-separated `threat_level[in]=CRITICAL,HIGH`. Unknown threat levels return 400.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of requesters to return.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.reporting.runtime_security.interactions.<a href="src/hiddenlayer/reporting/runtime_security/interactions/client.py#L199-L271">top_models</a>(...) -> TopModelsByInteractionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a `model_interaction_count` series, in descending order of `total`. Each point is a model name, its number of interactions, and that number for each policy outcome. An interaction with an empty model name is not counted. An unknown outcome counts as `NONE`. An interaction with no policy outcome counts in `total` only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.interactions.top_models(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` — The end of the time range, in RFC 3339 format. The range includes this time. Empty values default to the current time.  When this time is at the start of a bucket, the response has one more bucket. That bucket counts only the data at exactly this time.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[TopModelsInteractionsRequestRequesterId]` — Limits the chart to interactions from the given requesters. Use `requester_id[eq]=<id>` or a comma-separated `requester_id[in]=<id>,<id>`. Empty values are ignored.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[TopModelsInteractionsRequestProjectId]` — Limits the chart to interactions in the given projects, matched on project ID (a UUID). Use `project_id[eq]=<id>` or a comma-separated `project_id[in]=<id>,<id>`.
    
</dd>
</dl>

<dl>
<dd>

**threat_level:** `typing.Optional[TopModelsInteractionsRequestThreatLevel]` — Limits the chart to interactions with at least one detection at the given threat levels. Detection counts (including the threat level and rule breakdowns) count only detections at those levels. Use `threat_level[eq]=HIGH` or a comma-separated `threat_level[in]=CRITICAL,HIGH`. Unknown threat levels return 400.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — The maximum number of models to return.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Reporting RuntimeSecurity Detections ThreatLevels
<details><summary><code>client.reporting.runtime_security.detections.threat_levels.<a href="src/hiddenlayer/reporting/runtime_security/detections/threat_levels/client.py#L31-L103">timeseries</a>(...) -> ThreatLevelTimeseriesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the `low_count`, `medium_count`, `high_count`, and `critical_count` series, with one point for each UTC time bucket. A bucket with no data has the value 0. A detection with a different risk level, or with no risk level, is not counted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.detections.threat_levels.timeseries(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` — The end of the time range, in RFC 3339 format. The range includes this time. Empty values default to the current time.  When this time is at the start of a bucket, the response has one more bucket. That bucket counts only the data at exactly this time.
    
</dd>
</dl>

<dl>
<dd>

**bin_size:** `typing.Optional[TimeseriesThreatLevelsRequestBinSize]` — The size of each time bucket. The server ignores letter case.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[TimeseriesThreatLevelsRequestRequesterId]` — Limits the chart to interactions from the given requesters. Use `requester_id[eq]=<id>` or a comma-separated `requester_id[in]=<id>,<id>`. Empty values are ignored.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[TimeseriesThreatLevelsRequestProjectId]` — Limits the chart to interactions in the given projects, matched on project ID (a UUID). Use `project_id[eq]=<id>` or a comma-separated `project_id[in]=<id>,<id>`.
    
</dd>
</dl>

<dl>
<dd>

**threat_level:** `typing.Optional[TimeseriesThreatLevelsRequestThreatLevel]` — Limits the chart to interactions with at least one detection at the given threat levels. Detection counts (including the threat level and rule breakdowns) count only detections at those levels. Use `threat_level[eq]=HIGH` or a comma-separated `threat_level[in]=CRITICAL,HIGH`. Unknown threat levels return 400.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Reporting RuntimeSecurity Interactions Traffic
<details><summary><code>client.reporting.runtime_security.interactions.traffic.<a href="src/hiddenlayer/reporting/runtime_security/interactions/traffic/client.py#L38-L110">timeseries</a>(...) -> RuntimeSecurityTrafficResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an `interaction_count` series and a `detection_count` series, with one point for each UTC time bucket. A bucket with no data has the value 0. `detection_count` counts each detection, so one interaction can add more than 1. Each point key is the start of a calendar bucket, so the first key can be earlier than `start_timestamp`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.interactions.traffic.timeseries(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` — The end of the time range, in RFC 3339 format. The range includes this time. Empty values default to the current time.  When this time is at the start of a bucket, the response has one more bucket. That bucket counts only the data at exactly this time.
    
</dd>
</dl>

<dl>
<dd>

**bin_size:** `typing.Optional[TimeseriesTrafficRequestBinSize]` — The size of each time bucket. The server ignores letter case.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[TimeseriesTrafficRequestRequesterId]` — Limits the chart to interactions from the given requesters. Use `requester_id[eq]=<id>` or a comma-separated `requester_id[in]=<id>,<id>`. Empty values are ignored.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[TimeseriesTrafficRequestProjectId]` — Limits the chart to interactions in the given projects, matched on project ID (a UUID). Use `project_id[eq]=<id>` or a comma-separated `project_id[in]=<id>,<id>`.
    
</dd>
</dl>

<dl>
<dd>

**threat_level:** `typing.Optional[TimeseriesTrafficRequestThreatLevel]` — Limits the chart to interactions with at least one detection at the given threat levels. Detection counts (including the threat level and rule breakdowns) count only detections at those levels. Use `threat_level[eq]=HIGH` or a comma-separated `threat_level[in]=CRITICAL,HIGH`. Unknown threat levels return 400.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Reporting RuntimeSecurity Interactions Traffic ControlActions
<details><summary><code>client.reporting.runtime_security.interactions.traffic.control_actions.<a href="src/hiddenlayer/reporting/runtime_security/interactions/traffic/control_actions/client.py#L31-L103">timeseries</a>(...) -> ControlActionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the `NONE`, `DETECT`, `REDACT`, and `BLOCK` series, in that order, with one point for each UTC time bucket. A bucket with no data has the value 0. The control action is the action that the integration applied. It can be different from the policy outcome, for example in monitor mode. An unknown action counts as `NONE`. An interaction with no control action is not counted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.reporting.runtime_security.interactions.traffic.control_actions.timeseries(
    start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**start_timestamp:** `datetime.datetime` 

The point in time to start the time series. The specified time must be 90 days or less from the current time.

[ISO-8601](https://www.w3.org/TR/NOTE-datetime) formatted string.
    
</dd>
</dl>

<dl>
<dd>

**end_timestamp:** `typing.Optional[datetime.datetime]` — The end of the time range, in RFC 3339 format. The range includes this time. Empty values default to the current time.  When this time is at the start of a bucket, the response has one more bucket. That bucket counts only the data at exactly this time.
    
</dd>
</dl>

<dl>
<dd>

**bin_size:** `typing.Optional[TimeseriesControlActionsRequestBinSize]` — The size of each time bucket. The server ignores letter case.
    
</dd>
</dl>

<dl>
<dd>

**requester_id:** `typing.Optional[TimeseriesControlActionsRequestRequesterId]` — Limits the chart to interactions from the given requesters. Use `requester_id[eq]=<id>` or a comma-separated `requester_id[in]=<id>,<id>`. Empty values are ignored.
    
</dd>
</dl>

<dl>
<dd>

**project_id:** `typing.Optional[TimeseriesControlActionsRequestProjectId]` — Limits the chart to interactions in the given projects, matched on project ID (a UUID). Use `project_id[eq]=<id>` or a comma-separated `project_id[in]=<id>,<id>`.
    
</dd>
</dl>

<dl>
<dd>

**threat_level:** `typing.Optional[TimeseriesControlActionsRequestThreatLevel]` — Limits the chart to interactions with at least one detection at the given threat levels. Detection counts (including the threat level and rule breakdowns) count only detections at those levels. Use `threat_level[eq]=HIGH` or a comma-separated `threat_level[in]=CRITICAL,HIGH`. Unknown threat levels return 400.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ScanIndices Submission
<details><summary><code>client.scan_indices.submission.<a href="src/hiddenlayer/scan_indices/submission/client.py#L29-L87">create</a>(...)</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
from hiddenlayer.scan_indices.submission import ScanSubmissionSource, ScanSubmissionSourceSaas

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scan_indices.submission.create(
    scanner_type="hl_model_scanner",
    source=ScanSubmissionSource(
        saas=ScanSubmissionSourceSaas(
            requester_id="someone@hiddenlayer.com",
        ),
    ),
    scan_result={
        "file_results": [{"status": "done", "details": {"sha256": "fae6d75cb56ba5d9bf898b5b49a83d635668cf726f0a1b25cf7dbb1b299101d6"}}]
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scanner_type:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `ScanSubmissionSource` 
    
</dd>
</dl>

<dl>
<dd>

**scan_result:** `typing.Dict[str, typing.Any]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scans Jobs
<details><summary><code>client.scans.jobs.<a href="src/hiddenlayer/scans/jobs/client.py#L45-L99">request</a>(...) -> ScanJob</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, ScanJobInventory
from hiddenlayer.environment import HiddenLayerEnvironment
from hiddenlayer.scans.jobs import ScanJobRequestAccess

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.jobs.request(
    inventory=ScanJobInventory(
        model_name="some-model",
        model_version="",
        requesting_entity="some-user@example.com",
    ),
    access=ScanJobRequestAccess(
        source="HUGGING_FACE",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**inventory:** `ScanJobInventory` 
    
</dd>
</dl>

<dl>
<dd>

**access:** `ScanJobRequestAccess` — Access method for the location of files associated with the scan
    
</dd>
</dl>

<dl>
<dd>

**scan_id:** `typing.Optional[str]` — unique identifier for the scan
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[Status]` — Status of the scan
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.jobs.<a href="src/hiddenlayer/scans/jobs/client.py#L101-L147">retrieve</a>(...) -> ScanReportOfRecordV3</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.jobs.retrieve(
    scan_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**has_detections:** `typing.Optional[bool]` — Filter file_results to only those that have detections (and parents)
    
</dd>
</dl>

<dl>
<dd>

**include_threat_types:** `typing.Optional[IncludeThreatTypes]` — With true, the response keeps findings' threat types and advisories' severities, each file's `top_threat_type` and `top_severity` on the files endpoint, and each scan's `top_threat_type`, `findings_count` and `threat_types`, SARIF reports advisories that have a threat type, and the supply chain CSV export fills its `threat_type` column. Without it, they are left out, as they were before threat types. Ignored when threat types are disabled. Filters and sorts on threat types work without it. Any value other than true or false returns 400. Even with true, findings from scanners that predate threat types may have no `threat_type`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.jobs.<a href="src/hiddenlayer/scans/jobs/client.py#L149-L315">list</a>(...) -> ListJobsResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.jobs.list(
    start_time=datetime.datetime.fromisoformat("2025-05-27T00:00:00+00:00"),
    end_time=datetime.datetime.fromisoformat("2025-05-27T23:59:59+00:00"),
    scanner_version="1.0.0",
    detection_category="Embedded Payloads",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**include_threat_types:** `typing.Optional[IncludeThreatTypes]` — With true, the response keeps findings' threat types and advisories' severities, each file's `top_threat_type` and `top_severity` on the files endpoint, and each scan's `top_threat_type`, `findings_count` and `threat_types`, SARIF reports advisories that have a threat type, and the supply chain CSV export fills its `threat_type` column. Without it, they are left out, as they were before threat types. Ignored when threat types are disabled. Filters and sorts on threat types work without it. Any value other than true or false returns 400. Even with true, findings from scanners that predate threat types may have no `threat_type`.
    
</dd>
</dl>

<dl>
<dd>

**model_version_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Model Version IDs
    
</dd>
</dl>

<dl>
<dd>

**model_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Model ID
    
</dd>
</dl>

<dl>
<dd>

**start_time:** `typing.Optional[datetime.datetime]` — Start Time
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[datetime.datetime]` — End Time
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[ListJobsRequestSeverity]` — Comma-separated severities. A scan matches when its highest detection severity is a listed severity. Advisories don't count.
    
</dd>
</dl>

<dl>
<dd>

**threat_type:** `typing.Optional[typing.Union[ScanTopThreatType, typing.Sequence[ScanTopThreatType]]]` 

Comma-separated threat types. Returns 400 for an unknown value, when threat types are disabled, or with `severity`.
A scan matches when it has a finding of a listed type. `none` matches a done scan with no findings.
`unclassified` matches a scan with at least one detection that has no threat type, whatever its top threat type.
`finding_severity` pairs with this filter: a scan matches when a listed threat type's highest severity is a listed severity.
`sort` also accepts `threat_type`, which orders scans by top threat type. Descending puts them in the order that ranks the top threat type: malicious, suspicious, unclassified, vulnerable, advisory, none.
`sort` also accepts `top_severity`, which orders scans by the highest severity across all findings. Sorting by `severity` uses the scan's highest detection severity.
    
</dd>
</dl>

<dl>
<dd>

**finding_severity:** `typing.Optional[typing.Union[ListJobsRequestFindingSeverityItem, typing.Sequence[ListJobsRequestFindingSeverityItem]]]` 

Comma-separated severities: critical, high, medium, low, safe. Returns 400 for any other value, when threat types are disabled, or with `severity`.
Alone it matches when any of the scan's threat types has a listed highest severity.
Paired with `threat_type`, a scan matches when a listed threat type's highest severity is a listed severity.
`safe` means findings without a severity. Alone it matches scans whose findings all lack one, and scans with no findings and a `safe` severity. Paired with `threat_type`, it matches a listed type whose findings all lack one.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Statuses
    
</dd>
</dl>

<dl>
<dd>

**request_source:** `typing.Optional[typing.Union[ScanJobRequestSource, typing.Sequence[ScanJobRequestSource]]]` — Filter by request source using a comma-separated list
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by region of the discovered asset
    
</dd>
</dl>

<dl>
<dd>

**provider:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by model provider name
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

allow sorting by model name, status, severity, scan start time, asset region, model provider, or policy status ascending (+) or the default descending (-)

`policy_status` sorts by the scan's policy verdict. Descending puts `NONCOMPLIANT` first, then `COMPLIANT`, then scans without a verdict; ascending is the reverse.
    
</dd>
</dl>

<dl>
<dd>

**latest_per_model_version_only:** `typing.Optional[bool]` — only return latest result per model version
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[ListJobsRequestSource]` — source of model related to scans
    
</dd>
</dl>

<dl>
<dd>

**scanner_version:** `typing.Optional[str]` — filter by version of the scanner
    
</dd>
</dl>

<dl>
<dd>

**detection_category:** `typing.Optional[str]` — filter by a single detection category
    
</dd>
</dl>

<dl>
<dd>

**model_name:** `typing.Optional[ListJobsRequestModelName]` — filter by the model name
    
</dd>
</dl>

<dl>
<dd>

**compliance_status:** `typing.Optional[typing.Union[PolicyStatus, typing.Sequence[PolicyStatus]]]` — A comma separated list of rule set evaluation statuses to include
    
</dd>
</dl>

<dl>
<dd>

**deep_scan:** `typing.Optional[bool]` — When true, returns only scans that with files. When false, returns only scans without files. When not provided, returns all scans.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scans Upload
<details><summary><code>client.scans.upload.<a href="src/hiddenlayer/scans/upload/client.py#L37-L97">start</a>(...) -> StartUploadResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.upload.start(
    requesting_entity="requesting_entity",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**requesting_entity:** `str` — Requesting entity
    
</dd>
</dl>

<dl>
<dd>

**model_version:** `typing.Optional[str]` — Model version. When omitted or empty, the current Unix time in nanoseconds is used.
    
</dd>
</dl>

<dl>
<dd>

**model_name:** `typing.Optional[str]` — Model name. When omitted or empty, a name of the form `model-<uuid>` is generated.
    
</dd>
</dl>

<dl>
<dd>

**location_alias:** `typing.Optional[str]` — Requested location alias
    
</dd>
</dl>

<dl>
<dd>

**request_source:** `typing.Optional[ScanJobRequestSource]` 
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Optional[str]` — Specifies the platform or service where the model originated before being scanned
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.upload.<a href="src/hiddenlayer/scans/upload/client.py#L99-L129">complete_all</a>(...) -> CompleteAllUploadResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.upload.complete_all(
    scan_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scans Results
<details><summary><code>client.scans.results.<a href="src/hiddenlayer/scans/results/client.py#L30-L104">list_files</a>(...) -> ListFilesResultsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a cursor-paginated list of file results for a given scan. Results are sorted by compliance status, then highest detection severity, then file path.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.results.list_files(
    scan_id="00000000-0000-0000-0000-000000000000",
    page_size=50,
    sort="-compliance_verdict,+severity_order",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**include_threat_types:** `typing.Optional[IncludeThreatTypes]` — With true, the response keeps findings' threat types and advisories' severities, each file's `top_threat_type` and `top_severity` on the files endpoint, and each scan's `top_threat_type`, `findings_count` and `threat_types`, SARIF reports advisories that have a threat type, and the supply chain CSV export fills its `threat_type` column. Without it, they are left out, as they were before threat types. Ignored when threat types are disabled. Filters and sorts on threat types work without it. Any value other than true or false returns 400. Even with true, findings from scanners that predate threat types may have no `threat_type`.
    
</dd>
</dl>

<dl>
<dd>

**has_detections:** `typing.Optional[bool]` — When true, only return files that have detections
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Number of items to return per page
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` 

Comma-separated sort fields, each ascending (`+`) or descending (`-` or no prefix).
Ties are broken by file path as shown, then by file result ID, both ascending unless the sort already includes them. A hidden path sorts by its label, such as "Customer Model".
- `compliance_verdict`: by policy verdict, alphabetically. Ascending puts files without a verdict first, then `COMPLIANT`, then `NONCOMPLIANT`; descending puts `NONCOMPLIANT` first.
- `severity_order`: by the file's highest detection severity, as a rank. Ascending puts critical first.
- `file_path`: by file path.
An unknown sort field returns 422.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.results.<a href="src/hiddenlayer/scans/results/client.py#L106-L145">sarif</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.results.sarif(
    scan_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**include_threat_types:** `typing.Optional[IncludeThreatTypes]` — With true, the response keeps findings' threat types and advisories' severities, each file's `top_threat_type` and `top_severity` on the files endpoint, and each scan's `top_threat_type`, `findings_count` and `threat_types`, SARIF reports advisories that have a threat type, and the supply chain CSV export fills its `threat_type` column. Without it, they are left out, as they were before threat types. Ignored when threat types are disabled. Filters and sorts on threat types work without it. Any value other than true or false returns 400. Even with true, findings from scanners that predate threat types may have no `threat_type`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.results.<a href="src/hiddenlayer/scans/results/client.py#L147-L188">retrieve_summary</a>(...) -> ScanReportSummaryResponseV3</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns aggregated summary information for a scan without file-level results.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.results.retrieve_summary(
    scan_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**include_threat_types:** `typing.Optional[IncludeThreatTypes]` — With true, the response keeps findings' threat types and advisories' severities, each file's `top_threat_type` and `top_severity` on the files endpoint, and each scan's `top_threat_type`, `findings_count` and `threat_types`, SARIF reports advisories that have a threat type, and the supply chain CSV export fills its `threat_type` column. Without it, they are left out, as they were before threat types. Ignored when threat types are disabled. Filters and sorts on threat types work without it. Any value other than true or false returns 400. Even with true, findings from scanners that predate threat types may have no `threat_type`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scans Reports
<details><summary><code>client.scans.reports.<a href="src/hiddenlayer/scans/reports/client.py#L38-L93">list</a>(...) -> ListReportsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a cursor-paginated list of scan reports.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.reports.list(
    page_size=5,
    limit=5,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 

Number of items to return per page.
The use of `limit` is preferred, and it takes precedence over `page_size`.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of items to return per page.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**time:** `typing.Optional[ListReportsRequestTime]` — Time range for the report
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scans Reports Csv
<details><summary><code>client.scans.reports.csv.<a href="src/hiddenlayer/scans/reports/csv/client.py#L27-L77">create</a>(...) -> CreateCsvResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Asynchronously initiates generation of a CSV scan report containing all scan results for the given time range.
Returns an ephemeral job ID that can be used to check the status of the export and download the file.
File is stored for 30 days once generated.

Constraints:
- Both `time[gte]` and `time[lte]` are required
- Date range cannot exceed 31 days
- Dates must be in RFC3339 format (e.g., 2023-01-01T00:00:00Z)
- Only scans with status "done" will be included in the export
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
from hiddenlayer.scans.reports.csv import CreateCsvRequestTime
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.reports.csv.create(
    time=CreateCsvRequestTime(
        gte=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        lte=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**time:** `CreateCsvRequestTime` — Time range for scan results (both gte and lte are required, max 31 day range)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.reports.csv.<a href="src/hiddenlayer/scans/reports/csv/client.py#L79-L108">get</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks the status to see if the CSV file is ready to download.  If the CSV file is ready the file will be returned in the response.  Files are stored for 30 days. If the report_id is lost, the report can be re-generated by re-submitting the request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.reports.csv.get(
    report_id="report_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**report_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scans Reports SupplyChain Csv
<details><summary><code>client.scans.reports.supply_chain.csv.<a href="src/hiddenlayer/scans/reports/supply_chain/csv/client.py#L35-L221">create</a>(...) -> CreateCsvResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Asynchronously initiates generation of a supply chain CSV report containing scan results matching the specified filters.
Returns an ephemeral report ID that can be used to check the status of the export and download the file.
File is stored for 30 days once generated.

**Row Limit**: Exports at most 10,000 rows, in `sort` order (most recent first by default). To export more,
send further requests with `offset`.

**Filtering**: Supports the same filtering parameters as the Query endpoint (GET /scan/v3/results).

**Sorting**: Supports sorting via the `sort` parameter. Results can be ordered by any CSV column.

**Columns**: The CSV columns can be customized using the optional `column_list` query parameter.
If not specified, defaults to: name, detections, scanned_on, policy_status, origin, threat_level.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment
import datetime

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.reports.supply_chain.csv.create(
    start_time=datetime.datetime.fromisoformat("2025-05-27T00:00:00+00:00"),
    end_time=datetime.datetime.fromisoformat("2025-05-27T23:59:59+00:00"),
    scanner_version="1.0.0",
    detection_category="Embedded Payloads",
    region="us-east-1",
    provider="aws",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**include_threat_types:** `typing.Optional[IncludeThreatTypes]` — With true, the response keeps findings' threat types and advisories' severities, each file's `top_threat_type` and `top_severity` on the files endpoint, and each scan's `top_threat_type`, `findings_count` and `threat_types`, SARIF reports advisories that have a threat type, and the supply chain CSV export fills its `threat_type` column. Without it, they are left out, as they were before threat types. Ignored when threat types are disabled. Filters and sorts on threat types work without it. Any value other than true or false returns 400. Even with true, findings from scanners that predate threat types may have no `threat_type`.
    
</dd>
</dl>

<dl>
<dd>

**column_list:** `typing.Optional[str]` 

Comma-separated list of columns to include in the CSV export.
Allowed values: name, detections, scanned_on, policy_status, origin, region, provider, threat_level.
If not specified, defaults to: name, detections, scanned_on, policy_status, origin, threat_level.
    
</dd>
</dl>

<dl>
<dd>

**model_version_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by model version IDs (comma-separated)
    
</dd>
</dl>

<dl>
<dd>

**model_ids:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by model IDs (comma-separated)
    
</dd>
</dl>

<dl>
<dd>

**start_time:** `typing.Optional[datetime.datetime]` — Filter scans with start time greater than or equal to this value
    
</dd>
</dl>

<dl>
<dd>

**end_time:** `typing.Optional[datetime.datetime]` — Filter scans with start time less than or equal to this value
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[CreateCsvRequestSeverity]` — Comma-separated severities. A scan matches when its highest detection severity is a listed severity. Advisories don't count.
    
</dd>
</dl>

<dl>
<dd>

**threat_type:** `typing.Optional[typing.Union[ScanTopThreatType, typing.Sequence[ScanTopThreatType]]]` 

Comma-separated threat types. Returns 400 for an unknown value, when threat types are disabled, or with `severity`.
A scan matches when it has a finding of a listed type. `none` matches a done scan with no findings.
`unclassified` matches a scan with at least one detection that has no threat type, whatever its top threat type.
`finding_severity` pairs with this filter: a scan matches when a listed threat type's highest severity is a listed severity.
`sort` also accepts `threat_type`, which orders scans by top threat type. Descending puts them in the order that ranks the top threat type: malicious, suspicious, unclassified, vulnerable, advisory, none.
`sort` also accepts `top_severity`, which orders scans by the highest severity across all findings. Sorting by `severity` or `threat_level` uses the scan's highest detection severity.
`column_list` also accepts `threat_type`, with the header Threat Type: the scan's top threat type, as the scan list returns it. Its cells are empty unless `include_threat_types` is true and threat types are enabled. It is not a default column.
    
</dd>
</dl>

<dl>
<dd>

**finding_severity:** `typing.Optional[typing.Union[CreateCsvRequestFindingSeverityItem, typing.Sequence[CreateCsvRequestFindingSeverityItem]]]` 

Comma-separated severities: critical, high, medium, low, safe. Returns 400 for any other value, when threat types are disabled, or with `severity`.
Alone it matches when any of the scan's threat types has a listed highest severity.
Paired with `threat_type`, a scan matches when a listed threat type's highest severity is a listed severity.
`safe` means findings without a severity. Alone it matches scans whose findings all lack one, and scans with no findings and a `safe` severity. Paired with `threat_type`, it matches a listed type whose findings all lack one.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by scan status (comma-separated)
    
</dd>
</dl>

<dl>
<dd>

**compliance_status:** `typing.Optional[typing.Union[PolicyStatus, typing.Sequence[PolicyStatus]]]` — Filter by compliance status (comma-separated)
    
</dd>
</dl>

<dl>
<dd>

**request_source:** `typing.Optional[typing.Union[ScanJobRequestSource, typing.Sequence[ScanJobRequestSource]]]` — Filter by request source (comma-separated)
    
</dd>
</dl>

<dl>
<dd>

**scanner_version:** `typing.Optional[str]` — Filter by scanner version
    
</dd>
</dl>

<dl>
<dd>

**detection_category:** `typing.Optional[str]` — Filter by detection category
    
</dd>
</dl>

<dl>
<dd>

**model_name:** `typing.Optional[CreateCsvRequestModelName]` — Filter by model name (supports exact match or contains)
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[CreateCsvRequestSource]` — Filter by model source
    
</dd>
</dl>

<dl>
<dd>

**latest_per_model_version_only:** `typing.Optional[bool]` — Only return latest scan result per model version
    
</dd>
</dl>

<dl>
<dd>

**region:** `typing.Optional[str]` — Filter by asset region
    
</dd>
</dl>

<dl>
<dd>

**provider:** `typing.Optional[str]` — Filter by model provider
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of rows to export.
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` — Number of rows to skip.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Sort results by specified field. Prefix with `+` for ascending order, `-` or no prefix for descending.
Supported fields: name, detections, scanned_on, policy_status, origin, region, provider, threat_level, start_time, model_name, severity, status.

`policy_status` sorts by the scan's policy verdict. Descending puts `NONCOMPLIANT` first, then `COMPLIANT`, then scans without a verdict; ascending is the reverse.

Note: If multiple sort parameters are provided, only the first one will be applied.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.reports.supply_chain.csv.<a href="src/hiddenlayer/scans/reports/supply_chain/csv/client.py#L223-L254">get</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks the status to see if the supply chain CSV file is ready to download.
If the CSV file is ready the file will be returned in the response.
Files are stored for 30 days. If the report_id is lost, the report can be re-generated by re-submitting the request.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.reports.supply_chain.csv.get(
    report_id="report_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**report_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Scans Upload File
<details><summary><code>client.scans.upload.file.<a href="src/hiddenlayer/scans/upload/file/client.py#L27-L82">add</a>(...) -> AddFileResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.upload.file.add(
    scan_id="00000000-0000-0000-0000-000000000000",
    file_content_length=1000000,
    file_name="exampleFile.txt",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**file_content_length:** `int` — Added file size in bytes
    
</dd>
</dl>

<dl>
<dd>

**file_name:** `typing.Optional[str]` 

File name. One of `file-name` or `file-name-base64` must be provided.
When `file-name-base64` is present it takes precedence; otherwise this value is used.
    
</dd>
</dl>

<dl>
<dd>

**file_name_base64:** `typing.Optional[str]` 

UTF-8 friendly base64-encoded file name. Optional; when omitted, the server uses the `file-name` header.
One of `file-name` or `file-name-base64` must be provided.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scans.upload.file.<a href="src/hiddenlayer/scans/upload/file/client.py#L84-L117">complete</a>(...) -> CompleteFileResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.scans.upload.file.complete(
    scan_id="00000000-0000-0000-0000-000000000000",
    file_id="file_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## SupplyChain Scans
<details><summary><code>client.supply_chain.scans.<a href="src/hiddenlayer/supply_chain/scans/client.py#L28-L70">get</a>(...) -> typing.Optional[typing.Dict[str, typing.Any]]</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.supply_chain.scans.get(
    scan_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**include_threat_types:** `typing.Optional[IncludeThreatTypes]` — With true, returns the AIBOM that keeps threat types and rates advisories with their own severity, or the usual AIBOM for a scan saved without one. Without it, the AIBOM leaves threat types out and rates advisories `info`, as it did before threat types. Applies to both the CycloneDX and the SPDX AIBOM. Ignored when threat types are disabled. Any value other than true or false returns 400.
    
</dd>
</dl>

<dl>
<dd>

**accept:** `typing.Optional[GetScansRequestAccept]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.supply_chain.scans.<a href="src/hiddenlayer/supply_chain/scans/client.py#L72-L107">guidance</a>(...) -> GuidanceScansResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Remediation guidance is generated on-demand with AI assistance and may not be
immediately available.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.supply_chain.scans.guidance(
    scan_id="00000000-0000-0000-0000-000000000000",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**scan_id:** `str` — A Model Scan ID
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Triage Issues
<details><summary><code>client.triage.issues.<a href="src/hiddenlayer/triage/issues/client.py#L40-L110">list</a>(...) -> TriageIssueList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Lists the tenant's triage issues in the requested sort order. Pass the response's `next` back as `cursor` to read the following page; there is no offset. The cursor is a keyset position, so issues inserted or deleted elsewhere in the list do not shift the page boundary and do not cause a skip or a repeat. It is not stable against updates to the column being sorted on: an issue whose severity, status, or `updated_at` changes while a traversal is in progress moves relative to the cursor, and can be skipped or returned on more than one page. Callers that need exact handling should de-duplicate on issue `id` and treat a full traversal as approximate.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.triage.issues.list(
    sort="+severity",
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**q:** `typing.Optional[str]` — Search issues by text (searches identifier, description, asset, detection category, and source event identifier)
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[typing.Union[ThreatLevel, typing.Sequence[ThreatLevel]]]` — Filter issues by severity. Repeat the parameter (`severity=CRITICAL&severity=HIGH`) to match any of several.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[typing.Union[TriageStatus, typing.Sequence[TriageStatus]]]` — Filter issues by status. Repeat the parameter (`status=NEW&status=INVESTIGATING`) to match any of several. The open queue is `status=NEW&status=INVESTIGATING&status=ESCALATED`.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort field, ascending (+) or the default descending (-). `severity` sorts from most to least severe (`CRITICAL` first, `LOW` last), so an ascending `severity` sort returns the most severe issues first. `status` sorts by the ranks defined on `TriageStatus`. Neither sorts alphabetically. Ties are broken by issue id ascending, which makes the sort key total and is what the pagination cursor is positioned on. Changing `sort` invalidates a cursor; restart from the unparameterised request.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triage.issues.<a href="src/hiddenlayer/triage/issues/client.py#L112-L144">get</a>(...) -> TriageIssueDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns one issue with its full note history and `alert_spread`, the range of the alerts correlated into it. Read this before changing an issue: its `status` decides whether a `PATCH` is a change, a no-op or a reopen.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.triage.issues.get(
    issue_id="TRI-1042",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**issue_id:** `str` — Human-readable triage issue identifier, as returned in `id` (for example `TRI-1042`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triage.issues.<a href="src/hiddenlayer/triage/issues/client.py#L146-L222">update</a>(...) -> TriageIssueDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Changes an issue's status, severity, or both. This is how an issue
moves through triage: escalate it as a true positive, mark it a false
positive, close it, or reopen it. There is no separate verdict field;
`ESCALATED` is the true-positive outcome.

**Transitions.** Any status can move to any other status. A change is
rejected, and nothing is written, in exactly two cases:
- **422**: the status changes to `ESCALATED` or `FALSE_POSITIVE` and
  the request carries no `note` explaining why.
- **409**: the change moves the issue from `ESCALATED`, `CLOSED` or
  `FALSE_POSITIVE` back to `NEW` or `INVESTIGATING` while another of
  the tenant's `NEW` or `INVESTIGATING` issues holds the same
  correlation key.

**Retries are safe.** A field whose value already matches the issue
is not a change. When neither status nor severity changes, the
request writes nothing (no change note, no caller `note`, no
`updated_at` bump) and returns 200 with the issue as it stands.
Neither rule above applies to such a request, so re-sending an
escalation after a timeout returns 200, not 422 or 409. A `note` sent
without a change is dropped: add standalone notes with
`POST /triage/v1/issues/{issue_id}/notes`.

**What a change records.** The new values, a system note naming the
change (for example `Changed status to "ESCALATED".`) and the caller's
`note`, if any, are applied in one transaction, all attributed to the
caller: either all of them are written or none are. The caller's note
is recorded just after the system note, so it comes first in the
newest-first `notes`.

**Severity.** Setting severity pins it. Later correlated alerts no
longer raise it automatically, as they do for an issue whose severity
was never set by hand.

**Body.** `application/merge-patch+json` and `application/json` are
accepted with the same meaning; any other media type gets 415. A
field that is absent or `null` is left as it is; neither field can be
cleared.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer, TriageIssuePatchStatus
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.triage.issues.update(
    issue_id="TRI-1042",
    request=TriageIssuePatchStatus(
        status="FALSE_POSITIVE",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**issue_id:** `str` — Human-readable triage issue identifier, as returned in `id` (for example `TRI-1042`).
    
</dd>
</dl>

<dl>
<dd>

**request:** `TriageIssuePatch` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triage.issues.<a href="src/hiddenlayer/triage/issues/client.py#L224-L261">notes</a>(...) -> TriageNote</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Appends a note to an issue without changing its status or severity. Works on an issue in any status, including `CLOSED` and `FALSE_POSITIVE`. Notes are immutable and attributed to the caller. Unlike `PATCH`, this is not retry-safe: each successful call adds a note, so a retried request can record the same text twice. To record the reason for an escalation or a false-positive verdict, send it as `note` on the `PATCH` that makes the change instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.triage.issues.notes(
    issue_id="TRI-1042",
    text="Asked the app owner whether this project is the red-team sandbox; holding until they reply.",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**issue_id:** `str` — Human-readable triage issue identifier, as returned in `id` (for example `TRI-1042`).
    
</dd>
</dl>

<dl>
<dd>

**text:** `TriageNoteText` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.triage.issues.<a href="src/hiddenlayer/triage/issues/client.py#L263-L331">source_events</a>(...) -> TriageSourceEventList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Every alert the issue aggregates, most recently correlated first,
including the alert the issue was created from.

- **Count** — equals the issue's `duplicate_count`.
- **Spread** — an issue groups alerts sharing a capability, a detection
  category and an affected asset, so these can span many sessions or
  scans. This list, not the issue's first alert, is where the spread
  shows.
- **Scope** — this issue only, not its correlation key. A key passes
  to a new issue once the first is escalated or closed; alerts
  correlated into that earlier issue are not returned.
- **Ordering** — correlation time descending, fixed; there is no
  `sort`.
- **Paging** — lenient: an unrecognised or stale `cursor` restarts
  from the first page, and `limit` is clamped to 1–100, so neither
  produces a 400. De-duplicate on the alert id across pages.

"Source event" and "alert" name the same thing: a single detection
raised by a platform capability.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.triage.issues.source_events(
    issue_id="TRI-1042",
    limit=50,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**issue_id:** `str` — Human-readable triage issue identifier, as returned in `id` (for example `TRI-1042`).
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[Limit]` — Limit the number of items returned
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — Cursor for pagination, used to navigate through pages of results
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Triage Reports
<details><summary><code>client.triage.reports.<a href="src/hiddenlayer/triage/reports/client.py#L26-L77">list</a>() -> TriageReport</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

[BETA] This endpoint is not GA or Production ready and is subject to changes at any time. Breaking changes may occur.

Returns a summary of triage outcomes for the tenant: alert volume,
issues resolved without escalation, escalations by severity, weekly
outcome trends, and the most recent escalations. "Resolved" counts
both closed statuses, `CLOSED` and `FALSE_POSITIVE`, for issues that
were not escalated; it does not distinguish who resolved them.

- **Reporting window**: the current ISO week plus the three ISO weeks
  before it. It opens at 00:00 UTC on the Monday of that oldest week
  and runs to the time of the request, so it spans between 21 and 28
  days depending on which weekday the request is made — not a rolling
  28-day window.
- **Windowed**: `totals.ingested`, `totals.resolved_by_soc`,
  `totals.median_minutes_to_triage` and `outcomes_by_week`.
  `totals.escalated`, `escalations_by_severity` and
  `recent_escalations` are not windowed and cover the tenant's issues
  across all time.
- **State-based versus transition-based**: `totals.escalated`,
  `escalations_by_severity` and `recent_escalations` are state-based —
  they count issues whose status is `ESCALATED` when the report is
  read, so an issue escalated and later closed drops out of them.
  `outcomes_by_week[].escalated` and `outcomes_by_week[].resolved` are
  transition-based — they count status changes recorded during a week
  and are not re-evaluated against the issue's current status.
  `totals.resolved_by_soc` mixes both: it needs the transition in the
  window and a closed status at read time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from hiddenlayer import HiddenLayer
from hiddenlayer.environment import HiddenLayerEnvironment

client = HiddenLayer(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    environment=HiddenLayerEnvironment.PROD_US,
)

client.triage.reports.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

