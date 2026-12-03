from __future__ import annotations

import json
import subprocess
import sys
import threading
import warnings
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, Callable, Dict, Iterable, Iterator, List, Optional, Sequence, Set, Type, Union
from urllib.parse import parse_qs

import httpx
import pytest

import hiddenlayer
from hiddenlayer import AsyncHiddenLayer, HiddenLayer, HiddenLayerEnvironment
from hiddenlayer._beta_endpoints import BETA_ENDPOINTS
from hiddenlayer.base_client import AsyncBaseClient, BaseClient
from hiddenlayer.client import MISSING_CREDENTIALS_MESSAGE
from hiddenlayer.core.api_error import ApiError
from hiddenlayer.lib import (
    AsyncCommunityScanner,
    AsyncEvaluationSessionsResource,
    AsyncModelScanner,
    BetaWarning,
    CommunityScanner,
    EvaluationSessionsResource,
    ModelScanner,
)
from hiddenlayer.lib._beta import AsyncBetaWarningHook, BetaWarningHook

PROD_US = "https://api.us.hiddenlayer.ai"
PROD_EU = "https://api.eu.hiddenlayer.ai"
MODEL_ID = "0b6f1c1e-7a3e-4d42-9c55-1f2e3d4c5b6a"
CREDENTIAL_VARIABLES = (
    "HIDDENLAYER_TOKEN",
    "HIDDENLAYER_CLIENT_ID",
    "HIDDENLAYER_CLIENT_SECRET",
    "HIDDENLAYER_BASE_URL",
)
CLIENT_CREDENTIALS: Dict[str, Any] = {"client_id": "client-1", "client_secret": "secret-1"}
TOKEN_CALL = {"grant_type": "client_credentials", "client_id": "client-2", "client_secret": "secret-2"}
TOKEN_CALL_REQUEST = {
    "method": "POST",
    "url": f"{PROD_US}/oauth2/token",
    "authorization": None,
    "content-type": "application/x-www-form-urlencoded",
    "form": {"grant_type": ["client_credentials"], "client_id": ["client-2"], "client_secret": ["secret-2"]},
}


class RecordingApi:
    """Answers every API request with 204, and the token endpoint with an access token that lasts expires_in seconds."""

    def __init__(self, expires_in: int = 3600) -> None:
        self.requests: List[httpx.Request] = []
        self.expires_in = expires_in

    @property
    def transport(self) -> httpx.MockTransport:
        return httpx.MockTransport(self._handle)

    def _handle(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        if request.url.path.endswith("/oauth2/token"):
            form = parse_qs(request.content.decode())
            token = f"access-token-for-{form['client_id'][0]}"
            return httpx.Response(
                200, json={"access_token": token, "token_type": "Bearer", "expires_in": self.expires_in}
            )
        return httpx.Response(204)

    @property
    def token_http_requests(self) -> List[httpx.Request]:
        return [r for r in self.requests if r.url.path.endswith("/oauth2/token")]

    @property
    def token_requests(self) -> List[Dict[str, List[str]]]:
        return [parse_qs(r.content.decode()) for r in self.token_http_requests]

    @property
    def api_requests(self) -> List[httpx.Request]:
        return [r for r in self.requests if not r.url.path.endswith("/oauth2/token")]

    @property
    def authorization(self) -> Optional[str]:
        return self.api_requests[-1].headers.get("authorization")


def sync_client(api: RecordingApi, **options: Any) -> HiddenLayer:
    return HiddenLayer(httpx_client=httpx.Client(transport=api.transport), max_retries=0, **options)


def async_client(api: RecordingApi, **options: Any) -> AsyncHiddenLayer:
    return AsyncHiddenLayer(httpx_client=httpx.AsyncClient(transport=api.transport), max_retries=0, **options)


async def fetch_hl_token() -> str:
    return "hl-token"


def describe_token_request(request: httpx.Request) -> Dict[str, Any]:
    return {
        "method": request.method,
        "url": str(request.url),
        "authorization": request.headers.get("authorization"),
        "content-type": request.headers.get("content-type"),
        "form": parse_qs(request.content.decode()),
    }


def beta_request() -> httpx.Request:
    """A request to whichever beta endpoint the API lists first, so the test survives any regeneration."""
    if not BETA_ENDPOINTS:
        pytest.skip("the API has no beta endpoints")
    method, pattern = BETA_ENDPOINTS[0]
    path = "/".join("abc123" if part.startswith("{") else part for part in pattern.split("/"))
    return httpx.Request(method, f"{PROD_US}{path}")


def beta_warnings(caught: Iterable[warnings.WarningMessage]) -> List[str]:
    """The beta warnings only: the GC can finalize a socket another test leaked and add a ResourceWarning."""
    return [str(w.message).split(":")[0] for w in caught if issubclass(w.category, BetaWarning)]


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    for variable in CREDENTIAL_VARIABLES:
        monkeypatch.delenv(variable, raising=False)


HttpxClient = Union[httpx.Client, httpx.AsyncClient]


def _recording(built: List[HttpxClient], init: Callable[..., None]) -> Callable[..., None]:
    def recording_init(self: HttpxClient, *args: Any, **kwargs: Any) -> None:
        init(self, *args, **kwargs)
        built.append(self)

    return recording_init


@pytest.fixture
def built_http_clients(monkeypatch: pytest.MonkeyPatch) -> List[HttpxClient]:
    """Every httpx client constructed during the test, by the wrapper or by the generated client under it."""
    built: List[HttpxClient] = []
    for client_class in (httpx.Client, httpx.AsyncClient):
        monkeypatch.setattr(client_class, "__init__", _recording(built, client_class.__init__))
    return built


def closed(http_clients: List[HttpxClient]) -> Set[bool]:
    return {http_client.is_closed for http_client in http_clients}


DEFAULT_ASYNC_CLIENT = {"httpx": "AsyncClient", "aiohttp": "HttpxAiohttpClient"}


@pytest.fixture(params=["httpx", pytest.param("aiohttp", marks=pytest.mark.aiohttp)])
def async_transport(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> str:
    """What the default async client sends with: httpx itself, by hiding the aiohttp extra, or the extra."""
    if request.param == "httpx":
        monkeypatch.setitem(sys.modules, "httpx_aiohttp", None)
    return str(request.param)


class _LocalApiHandler(BaseHTTPRequestHandler):
    # Keep-alive, so a client that is never closed still holds a connection when the script ends.
    protocol_version = "HTTP/1.1"

    def _answer(self) -> None:
        self.rfile.read(int(self.headers.get("content-length", 0)))
        body = b""
        if self.path == "/oauth2/token":
            body = json.dumps({"access_token": "local-token", "token_type": "Bearer", "expires_in": 3600}).encode()
        self.send_response(200 if body else 204)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_POST = do_DELETE = _answer

    def log_message(self, format: str, *args: Any) -> None:
        pass


class _HangingUpApiHandler(_LocalApiHandler):
    # HTTP/1.0: the server closes each connection, so an unclosed client holds no socket for Python to report.
    protocol_version = "HTTP/1.0"


def _serve(handler: Type[BaseHTTPRequestHandler]) -> Iterator[str]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    # A short poll, so shutdown() returns at once instead of after serve_forever's default half second.
    threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()


@pytest.fixture
def local_api_url() -> Iterator[str]:
    """An API on a real socket, for clients in another process: it answers as RecordingApi does."""
    yield from _serve(_LocalApiHandler)


@pytest.fixture
def hanging_up_api_url() -> Iterator[str]:
    """The same API, closing each connection once it has answered."""
    yield from _serve(_HangingUpApiHandler)


CLOSING_SCRIPTS = {
    "with": f"""
import sys
from hiddenlayer import HiddenLayer

with HiddenLayer(base_url=sys.argv[1], client_id="client-1", client_secret="secret-1") as client:
    client.models.delete("{MODEL_ID}")
""",
    "async with": f"""
import asyncio, sys
if sys.argv[2] == "httpx":
    sys.modules["httpx_aiohttp"] = None
from hiddenlayer import AsyncHiddenLayer

async def main() -> None:
    async with AsyncHiddenLayer(base_url=sys.argv[1], client_id="client-1", client_secret="secret-1") as client:
        assert type(client._client_wrapper.httpx_client.httpx_client).__name__ == sys.argv[3]
        await client.models.delete("{MODEL_ID}")

asyncio.run(main())
""",
    "aclose twice": f"""
import asyncio, sys
if sys.argv[2] == "httpx":
    sys.modules["httpx_aiohttp"] = None
from hiddenlayer import AsyncHiddenLayer

async def main() -> None:
    client = AsyncHiddenLayer(base_url=sys.argv[1], client_id="client-1", client_secret="secret-1")
    assert type(client._client_wrapper.httpx_client.httpx_client).__name__ == sys.argv[3]
    await client.models.delete("{MODEL_ID}")
    await client.aclose()
    await client.aclose()

asyncio.run(main())
""",
}


# BetaWarning aside: a regeneration can mark any endpoint beta.
NEVER_CLOSING_SCRIPTS = {
    "sync": f"""
import sys, warnings
from hiddenlayer import BetaWarning, HiddenLayer

warnings.simplefilter("ignore", BetaWarning)
client = HiddenLayer(base_url=sys.argv[1], client_id="client-1", client_secret="secret-1")
client.models.delete("{MODEL_ID}")
print("done")
""",
    "async": f"""
import asyncio, sys, warnings
sys.modules["httpx_aiohttp"] = None
from hiddenlayer import AsyncHiddenLayer, BetaWarning

warnings.simplefilter("ignore", BetaWarning)

async def main() -> None:
    client = AsyncHiddenLayer(base_url=sys.argv[1], client_id="client-1", client_secret="secret-1")
    await client.models.delete("{MODEL_ID}")
    print("done")

asyncio.run(main())
""",
}


def run_script(script: str, *arguments: str, flags: Sequence[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *flags, "-c", script, *arguments], capture_output=True, text=True, timeout=60
    )


def left_open_by(script: str, *arguments: str) -> List[str]:
    """Runs a script as `python -X dev` and returns what it reports as still open when it exits."""
    result = run_script(script, *arguments, flags=("-X", "dev", "-W", "error::ResourceWarning"))
    assert result.returncode == 0, result.stderr
    # Python's ResourceWarnings say "unclosed", aiohttp's log records "Unclosed".
    return [line for line in result.stderr.splitlines() if "ResourceWarning" in line or "nclosed" in line]


class TestCredentials:
    def test_a_token_argument_is_sent_as_the_bearer_token(self) -> None:
        api = RecordingApi()

        sync_client(api, token="  hl-token-from-argument\n").models.delete(MODEL_ID)

        assert api.authorization == "Bearer hl-token-from-argument"
        assert api.token_requests == []

    def test_a_token_function_is_called_for_every_request(self) -> None:
        api = RecordingApi()
        tokens = iter(["first-token", "second-token"])
        client = sync_client(api, token=lambda: next(tokens))

        client.models.delete(MODEL_ID)
        client.models.delete(MODEL_ID)

        assert [r.headers["authorization"] for r in api.api_requests] == ["Bearer first-token", "Bearer second-token"]

    def test_client_credentials_are_exchanged_once_for_an_access_token(self) -> None:
        api = RecordingApi()
        client = sync_client(api, client_id="client-from-argument", client_secret="secret-from-argument")

        client.models.delete(MODEL_ID)
        client.models.delete(MODEL_ID)

        assert api.token_requests == [
            {
                "grant_type": ["client_credentials"],
                "client_id": ["client-from-argument"],
                "client_secret": ["secret-from-argument"],
            }
        ]
        assert api.authorization == "Bearer access-token-for-client-from-argument"

    @pytest.mark.parametrize(("expires_in", "exchanges"), [(60, 2), (180, 1)])
    def test_the_access_token_is_renewed_two_minutes_before_it_expires(self, expires_in: int, exchanges: int) -> None:
        api = RecordingApi(expires_in=expires_in)
        client = sync_client(api, **CLIENT_CREDENTIALS)

        client.models.delete(MODEL_ID)
        client.models.delete(MODEL_ID)

        assert len(api.token_requests) == exchanges

    def test_the_token_variable_is_read_when_the_client_is_constructed(self, monkeypatch: pytest.MonkeyPatch) -> None:
        api = RecordingApi()
        monkeypatch.setenv("HIDDENLAYER_TOKEN", "hl-token-from-environment")

        sync_client(api).models.delete(MODEL_ID)

        assert api.authorization == "Bearer hl-token-from-environment"

    def test_the_client_credential_variables_are_read_when_the_client_is_constructed(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        api = RecordingApi()
        monkeypatch.setenv("HIDDENLAYER_CLIENT_ID", "client-from-environment")
        monkeypatch.setenv("HIDDENLAYER_CLIENT_SECRET", "secret-from-environment")

        sync_client(api).models.delete(MODEL_ID)

        assert api.token_requests[0]["client_secret"] == ["secret-from-environment"]
        assert api.authorization == "Bearer access-token-for-client-from-environment"

    @pytest.mark.parametrize(
        ("arguments", "expected"),
        [
            ({"token": "argument-token"}, "Bearer argument-token"),
            (
                {"token": "argument-token", "client_id": "argument-client", "client_secret": "argument-secret"},
                "Bearer argument-token",
            ),
            (
                {"client_id": "argument-client", "client_secret": "argument-secret"},
                "Bearer access-token-for-argument-client",
            ),
            ({"client_id": "argument-client"}, "Bearer access-token-for-argument-client"),
            ({"client_secret": "argument-secret"}, "Bearer access-token-for-environment-client"),
            ({}, "Bearer environment-token"),
            ({"token": "", "client_id": " ", "client_secret": ""}, "Bearer environment-token"),
        ],
    )
    def test_arguments_win_over_the_environment_and_a_token_over_client_credentials(
        self, monkeypatch: pytest.MonkeyPatch, arguments: Dict[str, str], expected: str
    ) -> None:
        api = RecordingApi()
        monkeypatch.setenv("HIDDENLAYER_TOKEN", "environment-token")
        monkeypatch.setenv("HIDDENLAYER_CLIENT_ID", "environment-client")
        monkeypatch.setenv("HIDDENLAYER_CLIENT_SECRET", "environment-secret")

        sync_client(api, **arguments).models.delete(MODEL_ID)

        assert api.authorization == expected

    def test_without_credentials_the_client_is_built_and_each_request_says_what_to_set(self) -> None:
        api = RecordingApi()
        client = sync_client(api)

        with pytest.raises(ApiError) as raised:
            client.models.delete(MODEL_ID)

        assert raised.value.body == MISSING_CREDENTIALS_MESSAGE
        assert api.requests == []

    @pytest.mark.parametrize("variable", ["HIDDENLAYER_CLIENT_ID", "HIDDENLAYER_CLIENT_SECRET"])
    def test_one_client_credential_alone_is_no_credential(self, monkeypatch: pytest.MonkeyPatch, variable: str) -> None:
        api = RecordingApi()
        monkeypatch.setenv(variable, "only-half")

        with pytest.raises(ApiError) as raised:
            sync_client(api).models.delete(MODEL_ID)

        assert raised.value.body == MISSING_CREDENTIALS_MESSAGE

    def test_credentials_in_the_environment_at_import_are_not_used_once_they_are_unset(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The generated client's defaults are the variables as they were when the package was imported.
        defaults = BaseClient.__init__.__kwdefaults__
        monkeypatch.setitem(defaults, "client_id", "client-at-import")
        monkeypatch.setitem(defaults, "client_secret", "secret-at-import")
        api = RecordingApi()

        with pytest.raises(ApiError) as raised:
            sync_client(api).models.delete(MODEL_ID)

        assert raised.value.body == MISSING_CREDENTIALS_MESSAGE
        assert api.requests == []


class TestBaseUrl:
    @pytest.mark.parametrize(
        ("arguments", "expected"),
        [
            ({}, PROD_US),
            ({"environment": "prod-us"}, PROD_US),
            ({"environment": "prod-eu"}, PROD_EU),
            ({"environment": HiddenLayerEnvironment.PROD_EU}, PROD_EU),
            ({"base_url": "https://hiddenlayer.acme.example"}, "https://hiddenlayer.acme.example"),
            (
                {"base_url": "https://hiddenlayer.acme.example", "environment": "prod-eu"},
                "https://hiddenlayer.acme.example",
            ),
        ],
    )
    def test_base_url_wins_over_environment_which_defaults_to_prod_us(
        self, arguments: Dict[str, Any], expected: str
    ) -> None:
        api = RecordingApi()

        sync_client(api, token="hl-token", **arguments).models.delete(MODEL_ID)

        assert str(api.api_requests[-1].url) == f"{expected}/api/v2/models/{MODEL_ID}"

    @pytest.mark.parametrize(
        ("arguments", "expected"),
        [
            ({}, "https://hiddenlayer.from-environment.example"),
            ({"environment": "prod-eu"}, PROD_EU),
            ({"base_url": "https://hiddenlayer.acme.example"}, "https://hiddenlayer.acme.example"),
        ],
    )
    def test_the_base_url_variable_is_used_only_when_neither_argument_is_given(
        self, monkeypatch: pytest.MonkeyPatch, arguments: Dict[str, Any], expected: str
    ) -> None:
        api = RecordingApi()
        monkeypatch.setenv("HIDDENLAYER_BASE_URL", "https://hiddenlayer.from-environment.example")

        sync_client(api, token="hl-token", **arguments).models.delete(MODEL_ID)

        assert api.api_requests[-1].url.host == httpx.URL(expected).host

    def test_an_unknown_environment_name_is_refused(self) -> None:
        with pytest.raises(ValueError, match="Unknown environment: staging"):
            HiddenLayer(token="hl-token", environment="staging")  # type: ignore[arg-type]

    def test_the_token_endpoint_is_on_the_same_base_url(self) -> None:
        api = RecordingApi()

        sync_client(
            api, client_id="client-1", client_secret="secret-1", base_url="https://hiddenlayer.acme.example"
        ).models.delete(MODEL_ID)

        assert str(api.requests[0].url) == "https://hiddenlayer.acme.example/oauth2/token"


class TestHelpers:
    def test_the_client_has_the_scanners_and_red_team_sessions(self) -> None:
        client = HiddenLayer(token="hl-token")

        assert isinstance(client, BaseClient)
        assert type(client.model_scanner) is ModelScanner
        assert type(client.community_scanner) is CommunityScanner
        assert type(client.evaluation_sessions) is EvaluationSessionsResource
        assert client.model_scanner is client.model_scanner
        assert client.evaluation_sessions.red_team is client.evaluation_sessions.red_team

    def test_the_async_client_has_the_async_scanners_and_red_team_sessions(self) -> None:
        client = AsyncHiddenLayer(token="hl-token")

        assert isinstance(client, AsyncBaseClient)
        assert type(client.model_scanner) is AsyncModelScanner
        assert type(client.community_scanner) is AsyncCommunityScanner
        assert type(client.evaluation_sessions) is AsyncEvaluationSessionsResource
        assert client.community_scanner is client.community_scanner

    def test_the_package_exports_the_clients_and_the_names_3x_exported_from_lib(self) -> None:
        assert hiddenlayer.HiddenLayer is HiddenLayer
        assert hiddenlayer.AsyncHiddenLayer is AsyncHiddenLayer
        assert hiddenlayer.ModelScanner is ModelScanner
        assert hiddenlayer.AsyncModelScanner is AsyncModelScanner
        assert hiddenlayer.CommunityScanner is CommunityScanner
        assert hiddenlayer.AsyncCommunityScanner is AsyncCommunityScanner
        assert hiddenlayer.BetaWarning is BetaWarning
        assert callable(hiddenlayer.warn_beta)


class TestBetaWarnings:
    def test_the_first_call_to_a_beta_endpoint_warns_and_later_calls_do_not(self) -> None:
        api = RecordingApi()
        client = sync_client(api, token="hl-token")
        request = beta_request()
        low_level = client._client_wrapper.httpx_client

        with pytest.warns(BetaWarning) as caught:
            low_level.request(request.url.path, method=request.method)
        with warnings.catch_warnings(record=True) as later:
            warnings.simplefilter("always")
            low_level.request(request.url.path, method=request.method)

        assert beta_warnings(caught) == [f"[BETA] {' '.join(BETA_ENDPOINTS[0])}"]
        assert beta_warnings(later) == []
        assert len(api.api_requests) == 2

    def test_clients_that_share_an_httpx_client_share_one_hook_for_each_base_url(self) -> None:
        http_client = httpx.Client(transport=RecordingApi().transport)

        for _ in range(3):
            HiddenLayer(token="hl-token", httpx_client=http_client)
        HiddenLayer(token="hl-token", environment="prod-eu", httpx_client=http_client)

        hooks = http_client.event_hooks["request"]
        assert all(type(hook) is BetaWarningHook for hook in hooks)
        assert [hook.base_url for hook in hooks if isinstance(hook, BetaWarningHook)] == [PROD_US, PROD_EU]

    async def test_the_async_client_warns_on_the_first_call_to_a_beta_endpoint(self) -> None:
        api = RecordingApi()
        client = async_client(api, token="hl-token")
        request = beta_request()
        low_level = client._client_wrapper.httpx_client

        with pytest.warns(BetaWarning) as caught:
            await low_level.request(request.url.path, method=request.method)
            await low_level.request(request.url.path, method=request.method)

        assert beta_warnings(caught) == [f"[BETA] {' '.join(BETA_ENDPOINTS[0])}"]
        assert [type(hook) for hook in client._client_wrapper.httpx_client.httpx_client.event_hooks["request"]] == [
            AsyncBetaWarningHook
        ]


class TestAsyncCredentials:
    async def test_a_token_argument_is_sent_as_the_bearer_token(self) -> None:
        api = RecordingApi()

        await async_client(api, token="hl-token-from-argument").models.delete(MODEL_ID)

        assert api.authorization == "Bearer hl-token-from-argument"

    async def test_an_async_token_function_is_awaited_and_wins_over_everything_else(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        api = RecordingApi()
        monkeypatch.setenv("HIDDENLAYER_TOKEN", "environment-token")

        async def fetch_token() -> str:
            return "token-from-async-function"

        client = async_client(api, async_token=fetch_token, token="argument-token", client_id="argument-client")
        await client.models.delete(MODEL_ID)

        assert api.authorization == "Bearer token-from-async-function"

    async def test_client_credentials_are_exchanged_once_for_an_access_token(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        api = RecordingApi()
        monkeypatch.setenv("HIDDENLAYER_CLIENT_ID", "client-from-environment")
        monkeypatch.setenv("HIDDENLAYER_CLIENT_SECRET", "secret-from-environment")
        client = async_client(api, environment="prod-eu")

        await client.models.delete(MODEL_ID)
        await client.models.delete(MODEL_ID)

        assert len(api.token_requests) == 1
        assert str(api.requests[0].url) == f"{PROD_EU}/oauth2/token"
        assert api.authorization == "Bearer access-token-for-client-from-environment"

    @pytest.mark.parametrize(("expires_in", "exchanges"), [(60, 2), (180, 1)])
    async def test_the_access_token_is_renewed_two_minutes_before_it_expires(
        self, expires_in: int, exchanges: int
    ) -> None:
        api = RecordingApi(expires_in=expires_in)
        client = async_client(api, **CLIENT_CREDENTIALS)

        await client.models.delete(MODEL_ID)
        await client.models.delete(MODEL_ID)

        assert len(api.token_requests) == exchanges

    async def test_without_credentials_each_request_says_what_to_set(self) -> None:
        api = RecordingApi()
        client = async_client(api)

        with pytest.raises(ApiError) as raised:
            await client.models.delete(MODEL_ID)

        assert raised.value.body == MISSING_CREDENTIALS_MESSAGE
        assert api.requests == []

    async def test_credentials_in_the_environment_at_import_are_not_used_once_they_are_unset(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        defaults = AsyncBaseClient.__init__.__kwdefaults__
        monkeypatch.setitem(defaults, "client_id", "client-at-import")
        monkeypatch.setitem(defaults, "client_secret", "secret-at-import")
        api = RecordingApi()

        with pytest.raises(ApiError):
            await async_client(api).models.delete(MODEL_ID)

        assert api.requests == []


class TestTokenOperation:
    """oauth2.token never sends the client's own token: /oauth2/token accepts only Basic or no auth."""

    @pytest.mark.parametrize(
        "credentials",
        [CLIENT_CREDENTIALS, {"token": "hl-token"}, {}],
        ids=["client-credentials", "token", "no-credentials"],
    )
    def test_a_token_call_sends_no_authorization_header_and_returns_the_token(
        self, credentials: Dict[str, Any]
    ) -> None:
        api = RecordingApi()

        token = sync_client(api, **credentials).oauth2.token(**TOKEN_CALL)

        assert (token.access_token, token.token_type, token.expires_in) == ("access-token-for-client-2", "Bearer", 3600)
        assert [describe_token_request(r) for r in api.token_http_requests] == [TOKEN_CALL_REQUEST]

    @pytest.mark.parametrize(
        ("credentials", "authorization", "exchanged_client_ids"),
        [
            (CLIENT_CREDENTIALS, "Bearer access-token-for-client-1", ["client-1", "client-2"]),
            ({"token": "hl-token"}, "Bearer hl-token", ["client-2"]),
        ],
        ids=["client-credentials", "token"],
    )
    def test_other_requests_keep_the_clients_own_token(
        self, credentials: Dict[str, Any], authorization: str, exchanged_client_ids: List[str]
    ) -> None:
        api = RecordingApi()
        client = sync_client(api, **credentials)

        client.models.delete(MODEL_ID)
        client.oauth2.token(**TOKEN_CALL)
        client.models.delete(MODEL_ID)

        assert [r.headers.get("authorization") for r in api.api_requests] == [authorization, authorization]
        assert [form["client_id"][0] for form in api.token_requests] == exchanged_client_ids

    @pytest.mark.parametrize(
        "credentials",
        [CLIENT_CREDENTIALS, {"token": "hl-token"}, {"async_token": fetch_hl_token}, {}],
        ids=["client-credentials", "token", "async-token", "no-credentials"],
    )
    async def test_an_async_token_call_sends_no_authorization_header_and_returns_the_token(
        self, credentials: Dict[str, Any]
    ) -> None:
        api = RecordingApi()

        token = await async_client(api, **credentials).oauth2.token(**TOKEN_CALL)

        assert (token.access_token, token.token_type, token.expires_in) == ("access-token-for-client-2", "Bearer", 3600)
        assert [describe_token_request(r) for r in api.token_http_requests] == [TOKEN_CALL_REQUEST]

    @pytest.mark.parametrize(
        ("credentials", "authorization", "exchanged_client_ids"),
        [
            (CLIENT_CREDENTIALS, "Bearer access-token-for-client-1", ["client-1", "client-2"]),
            ({"token": "hl-token"}, "Bearer hl-token", ["client-2"]),
            ({"async_token": fetch_hl_token}, "Bearer hl-token", ["client-2"]),
        ],
        ids=["client-credentials", "token", "async-token"],
    )
    async def test_other_async_requests_keep_the_clients_own_token(
        self, credentials: Dict[str, Any], authorization: str, exchanged_client_ids: List[str]
    ) -> None:
        api = RecordingApi()
        client = async_client(api, **credentials)

        await client.models.delete(MODEL_ID)
        await client.oauth2.token(**TOKEN_CALL)
        await client.models.delete(MODEL_ID)

        assert [r.headers.get("authorization") for r in api.api_requests] == [authorization, authorization]
        assert [form["client_id"][0] for form in api.token_requests] == exchanged_client_ids


class TestClosing:
    @pytest.mark.parametrize(
        "credentials", [{"token": "hl-token"}, CLIENT_CREDENTIALS, {}], ids=["token", "client-credentials", "none"]
    )
    def test_close_closes_every_http_client_the_sdk_built_and_can_be_repeated(
        self, built_http_clients: List[HttpxClient], credentials: Dict[str, Any]
    ) -> None:
        client = HiddenLayer(**credentials)
        closed_before = closed(built_http_clients)

        client.close()
        client.close()

        assert closed_before == {False}
        assert closed(built_http_clients) == {True}

    def test_the_context_manager_yields_the_client_and_closes_it(self, built_http_clients: List[HttpxClient]) -> None:
        with HiddenLayer(**CLIENT_CREDENTIALS) as client:
            assert type(client) is HiddenLayer
            assert type(client.model_scanner) is ModelScanner
            assert closed(built_http_clients) == {False}

        assert closed(built_http_clients) == {True}

    def test_an_http_client_passed_in_stays_open(self) -> None:
        api = RecordingApi()
        http_client = httpx.Client(transport=api.transport)

        with HiddenLayer(httpx_client=http_client, **CLIENT_CREDENTIALS) as client:
            client.close()
        HiddenLayer(httpx_client=http_client, token="hl-token").models.delete(MODEL_ID)

        assert http_client.is_closed is False
        assert api.authorization == "Bearer hl-token"

    @pytest.mark.parametrize(
        ("options", "timeout", "follow_redirects"),
        [
            ({}, 60, True),
            ({"timeout": 20.0}, 20, True),
            ({"follow_redirects": False}, 60, False),
            ({"follow_redirects": None}, 60, False),
        ],
    )
    def test_the_http_client_the_sdk_builds_keeps_its_defaults(
        self, built_http_clients: List[HttpxClient], options: Dict[str, Any], timeout: float, follow_redirects: bool
    ) -> None:
        client = HiddenLayer(token="hl-token", **options)

        (http_client,) = built_http_clients
        assert http_client.timeout == httpx.Timeout(timeout)
        assert http_client.follow_redirects is follow_redirects
        assert client._client_wrapper.get_timeout() == timeout

    def test_a_script_that_uses_the_client_in_a_with_block_leaves_nothing_open(self, local_api_url: str) -> None:
        assert left_open_by(CLOSING_SCRIPTS["with"], local_api_url) == []


class TestAsyncClosing:
    @pytest.mark.parametrize(
        "credentials",
        [{"token": "hl-token"}, {"async_token": fetch_hl_token}, CLIENT_CREDENTIALS, {}],
        ids=["token", "async-token", "client-credentials", "none"],
    )
    async def test_aclose_closes_every_http_client_the_sdk_built_and_can_be_repeated(
        self, async_transport: str, built_http_clients: List[HttpxClient], credentials: Dict[str, Any]
    ) -> None:
        client = AsyncHiddenLayer(**credentials)
        closed_before = closed(built_http_clients)

        await client.aclose()
        await client.aclose()

        assert closed_before == {False}
        assert closed(built_http_clients) == {True}

    async def test_the_context_manager_yields_the_client_and_closes_it(
        self, async_transport: str, built_http_clients: List[HttpxClient]
    ) -> None:
        async with AsyncHiddenLayer(**CLIENT_CREDENTIALS) as client:
            assert type(client) is AsyncHiddenLayer
            assert type(client.model_scanner) is AsyncModelScanner
            assert closed(built_http_clients) == {False}

        assert closed(built_http_clients) == {True}

    async def test_an_http_client_passed_in_stays_open(self) -> None:
        api = RecordingApi()
        http_client = httpx.AsyncClient(transport=api.transport)

        async with AsyncHiddenLayer(httpx_client=http_client, **CLIENT_CREDENTIALS) as client:
            await client.aclose()
        await AsyncHiddenLayer(httpx_client=http_client, token="hl-token").models.delete(MODEL_ID)

        assert http_client.is_closed is False
        assert api.authorization == "Bearer hl-token"

    @pytest.mark.parametrize(
        ("options", "timeout", "follow_redirects"),
        [
            ({}, 60, True),
            ({"timeout": 20.0}, 20, True),
            ({"follow_redirects": False}, 60, False),
            ({"follow_redirects": None}, 60, False),
        ],
    )
    async def test_the_http_client_the_sdk_builds_keeps_its_defaults(
        self,
        async_transport: str,
        built_http_clients: List[HttpxClient],
        options: Dict[str, Any],
        timeout: float,
        follow_redirects: bool,
    ) -> None:
        client = AsyncHiddenLayer(token="hl-token", **options)

        (http_client,) = built_http_clients
        assert type(http_client).__name__ == DEFAULT_ASYNC_CLIENT[async_transport]
        assert http_client.timeout == httpx.Timeout(timeout)
        assert http_client.follow_redirects is follow_redirects
        assert client._client_wrapper.get_timeout() == timeout

    @pytest.mark.parametrize("closing", ["async with", "aclose twice"])
    def test_a_script_that_closes_the_client_leaves_nothing_open(
        self, async_transport: str, local_api_url: str, closing: str
    ) -> None:
        default_client = DEFAULT_ASYNC_CLIENT[async_transport]

        assert left_open_by(CLOSING_SCRIPTS[closing], local_api_url, async_transport, default_client) == []


class TestNeverClosing:
    """Without the aiohttp extra. With it, aiohttp reports the session a client leaves open."""

    @pytest.mark.parametrize("client", ["sync", "async"])
    def test_a_script_that_never_closes_its_client_ends_without_a_warning_or_an_error(
        self, hanging_up_api_url: str, client: str
    ) -> None:
        result = run_script(NEVER_CLOSING_SCRIPTS[client], hanging_up_api_url, flags=("-W", "error::ResourceWarning"))

        assert (result.returncode, result.stdout, result.stderr) == (0, "done\n", "")
