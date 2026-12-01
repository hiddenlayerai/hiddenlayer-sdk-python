import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    PreconditionFailedError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_access_apiKeys_secrets_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "access.api_keys.secrets.create.0"
    client = get_client(test_id)
    client.access.api_keys.secrets.create(
        id="00000000-0000-0000-0000-000000000000",
        if_match='"7da7a728-f910-11e6-942a-68f728c1ba70"',
    )
    verify_request_count(test_id, "POST", "/access/v2/api-keys/00000000-0000-0000-0000-000000000000/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "access.api_keys.secrets.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "access.api_keys.secrets.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "access.api_keys.secrets.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "access.api_keys.secrets.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "access.api_keys.secrets.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_precondition_failed_error() -> None:
    """Test create endpoint error response (PreconditionFailedError) with WireMock"""
    test_id = "access.api_keys.secrets.create.6"
    client = get_client(test_id)
    with pytest.raises(PreconditionFailedError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 412
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "access.api_keys.secrets.create.7"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "access.api_keys.secrets.create.8"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.access.api_keys.secrets.create(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys/id/secrets", None, 1)


def test_access_apiKeys_secrets_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "access.api_keys.secrets.delete.0"
    client = get_client(test_id)
    client.access.api_keys.secrets.delete(
        id="00000000-0000-0000-0000-000000000000",
        secret_id="01n1adc0r38r9n4m5p6t7w8x9y",
        if_match='"7da7a728-f910-11e6-942a-68f728c1ba70"',
    )
    verify_request_count(
        test_id,
        "DELETE",
        "/access/v2/api-keys/00000000-0000-0000-0000-000000000000/secrets/01n1adc0r38r9n4m5p6t7w8x9y",
        None,
        1,
    )


def test_access_apiKeys_secrets_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "access.api_keys.secrets.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.access.api_keys.secrets.delete(
            id="id",
            secret_id="secret_id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id/secrets/secret_id", None, 1)


def test_access_apiKeys_secrets_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "access.api_keys.secrets.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.access.api_keys.secrets.delete(
            id="id",
            secret_id="secret_id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id/secrets/secret_id", None, 1)


def test_access_apiKeys_secrets_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "access.api_keys.secrets.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.access.api_keys.secrets.delete(
            id="id",
            secret_id="secret_id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id/secrets/secret_id", None, 1)


def test_access_apiKeys_secrets_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "access.api_keys.secrets.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.access.api_keys.secrets.delete(
            id="id",
            secret_id="secret_id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id/secrets/secret_id", None, 1)


def test_access_apiKeys_secrets_delete_throws_precondition_failed_error() -> None:
    """Test delete endpoint error response (PreconditionFailedError) with WireMock"""
    test_id = "access.api_keys.secrets.delete.5"
    client = get_client(test_id)
    with pytest.raises(PreconditionFailedError) as exc_info:
        client.access.api_keys.secrets.delete(
            id="id",
            secret_id="secret_id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 412
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id/secrets/secret_id", None, 1)


def test_access_apiKeys_secrets_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "access.api_keys.secrets.delete.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.access.api_keys.secrets.delete(
            id="id",
            secret_id="secret_id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id/secrets/secret_id", None, 1)
