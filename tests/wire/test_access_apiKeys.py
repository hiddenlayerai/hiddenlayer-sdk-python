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


def test_access_apiKeys_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "access.api_keys.list_.0"
    client = get_client(test_id)
    client.access.api_keys.list(
        limit=50,
    )
    verify_request_count(test_id, "GET", "/access/v2/api-keys", {"limit": "50"}, 1)


def test_access_apiKeys_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "access.api_keys.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.access.api_keys.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "access.api_keys.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.access.api_keys.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "access.api_keys.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.access.api_keys.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "access.api_keys.list_.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.access.api_keys.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "access.api_keys.create.0"
    client = get_client(test_id)
    client.access.api_keys.create(
        name="ci-pipeline",
        permissions=["model:read", "model:write"],
    )
    verify_request_count(test_id, "POST", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "access.api_keys.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.access.api_keys.create(
            name="x",
            permissions=["permissions", "permissions"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "access.api_keys.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.access.api_keys.create(
            name="x",
            permissions=["permissions", "permissions"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "access.api_keys.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.access.api_keys.create(
            name="x",
            permissions=["permissions", "permissions"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "access.api_keys.create.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.access.api_keys.create(
            name="x",
            permissions=["permissions", "permissions"],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "access.api_keys.create.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.access.api_keys.create(
            name="x",
            permissions=["permissions", "permissions"],
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "access.api_keys.create.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.access.api_keys.create(
            name="x",
            permissions=["permissions", "permissions"],
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/api-keys", None, 1)


def test_access_apiKeys_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "access.api_keys.get.0"
    client = get_client(test_id)
    client.access.api_keys.get(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/access/v2/api-keys/00000000-0000-0000-0000-000000000000", None, 1)


def test_access_apiKeys_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "access.api_keys.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.access.api_keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "access.api_keys.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.access.api_keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "access.api_keys.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.access.api_keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "access.api_keys.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.access.api_keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "access.api_keys.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.access.api_keys.get(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "access.api_keys.delete.0"
    client = get_client(test_id)
    client.access.api_keys.delete(
        id="00000000-0000-0000-0000-000000000000",
        if_match='"7da7a728-f910-11e6-942a-68f728c1ba70"',
    )
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/00000000-0000-0000-0000-000000000000", None, 1)


def test_access_apiKeys_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "access.api_keys.delete.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.access.api_keys.delete(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "access.api_keys.delete.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.access.api_keys.delete(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "access.api_keys.delete.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.access.api_keys.delete(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "access.api_keys.delete.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.access.api_keys.delete(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_delete_throws_precondition_failed_error() -> None:
    """Test delete endpoint error response (PreconditionFailedError) with WireMock"""
    test_id = "access.api_keys.delete.5"
    client = get_client(test_id)
    with pytest.raises(PreconditionFailedError) as exc_info:
        client.access.api_keys.delete(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 412
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id", None, 1)


def test_access_apiKeys_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "access.api_keys.delete.6"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.access.api_keys.delete(
            id="id",
            if_match="ifMatch",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/access/v2/api-keys/id", None, 1)
