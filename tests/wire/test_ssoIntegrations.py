import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_ssoIntegrations_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "sso_integrations.list_.0"
    client = get_client(test_id)
    client.sso_integrations.list()
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "sso_integrations.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sso_integrations.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sso_integrations.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sso_integrations.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "sso_integrations.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.sso_integrations.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "sso_integrations.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.sso_integrations.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "sso_integrations.create.0"
    client = get_client(test_id)
    client.sso_integrations.create(
        type="saml_v2",
        name="name",
    )
    verify_request_count(test_id, "POST", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "sso_integrations.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sso_integrations.create(
            type="saml_v2",
            name="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sso_integrations.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sso_integrations.create(
            type="saml_v2",
            name="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "sso_integrations.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.sso_integrations.create(
            type="saml_v2",
            name="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "sso_integrations.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.sso_integrations.create(
            type="saml_v2",
            name="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "sso_integrations.create.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.sso_integrations.create(
            type="saml_v2",
            name="x",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/sso-integrations", None, 1)


def test_ssoIntegrations_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "sso_integrations.get.0"
    client = get_client(test_id)
    client.sso_integrations.get(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations/00000000-0000-0000-0000-000000000000", None, 1)


def test_ssoIntegrations_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "sso_integrations.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sso_integrations.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sso_integrations.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sso_integrations.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "sso_integrations.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.sso_integrations.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "sso_integrations.get.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.sso_integrations.get(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "sso_integrations.update.0"
    client = get_client(test_id)
    client.sso_integrations.update(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "PATCH", "/api/v2/sso-integrations/00000000-0000-0000-0000-000000000000", None, 1)


def test_ssoIntegrations_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "sso_integrations.update.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.sso_integrations.update(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sso_integrations.update.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.sso_integrations.update(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "sso_integrations.update.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.sso_integrations.update(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "sso_integrations.update.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.sso_integrations.update(
            id="id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/api/v2/sso-integrations/id", None, 1)


def test_ssoIntegrations_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "sso_integrations.update.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.sso_integrations.update(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PATCH", "/api/v2/sso-integrations/id", None, 1)
