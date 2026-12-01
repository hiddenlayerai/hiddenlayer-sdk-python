import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, InternalServerError, NotFoundError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_credentials_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "credentials.list_.0"
    client = get_client(test_id)
    client.credentials.list()
    verify_request_count(test_id, "GET", "/api/v2/credentials", None, 1)


def test_credentials_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "credentials.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.credentials.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/credentials", None, 1)


def test_credentials_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "credentials.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.credentials.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/credentials", None, 1)


def test_credentials_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "credentials.list_.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.credentials.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/credentials", None, 1)


def test_credentials_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "credentials.create.0"
    client = get_client(test_id)
    client.credentials.create(
        name="some-name",
    )
    verify_request_count(test_id, "POST", "/api/v2/credentials", None, 1)


def test_credentials_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "credentials.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.credentials.create(
            name="name",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/credentials", None, 1)


def test_credentials_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "credentials.create.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.credentials.create(
            name="name",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/credentials", None, 1)


def test_credentials_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "credentials.create.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.credentials.create(
            name="name",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/credentials", None, 1)


def test_credentials_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "credentials.delete.0"
    client = get_client(test_id)
    client.credentials.delete(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "DELETE", "/api/v2/credentials/00000000-0000-0000-0000-000000000000", None, 1)


def test_credentials_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "credentials.delete.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.credentials.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/credentials/id", None, 1)


def test_credentials_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "credentials.delete.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.credentials.delete(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/credentials/id", None, 1)
