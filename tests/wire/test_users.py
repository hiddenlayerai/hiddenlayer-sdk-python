import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    InternalServerError,
    NotFoundError,
    UnauthorizedError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_users_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "users.list_.0"
    client = get_client(test_id)
    client.users.list()
    verify_request_count(test_id, "GET", "/api/v2/users", None, 1)


def test_users_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/users", None, 1)


def test_users_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "users.list_.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.users.list()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/users", None, 1)


def test_users_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "users.create.0"
    client = get_client(test_id)
    client.users.create()
    verify_request_count(test_id, "POST", "/api/v2/users", None, 1)


def test_users_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.create()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/users", None, 1)


def test_users_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "users.create.2"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.users.create()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/users", None, 1)


def test_users_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "users.create.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.users.create()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/api/v2/users", None, 1)


def test_users_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "users.get.0"
    client = get_client(test_id)
    client.users.get(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "GET", "/api/v2/users/00000000-0000-0000-0000-000000000000", None, 1)


def test_users_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/users/id", None, 1)


def test_users_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.get.2"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/users/id", None, 1)


def test_users_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "users.get.3"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.users.get(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/users/id", None, 1)


def test_users_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "users.delete.0"
    client = get_client(test_id)
    client.users.delete(
        id="00000000-0000-0000-0000-000000000000",
    )
    verify_request_count(test_id, "DELETE", "/api/v2/users/00000000-0000-0000-0000-000000000000", None, 1)


def test_users_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "users.delete.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/users/id", None, 1)


def test_users_delete_throws_forbidden_error() -> None:
    """Test delete endpoint error response (ForbiddenError) with WireMock"""
    test_id = "users.delete.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/users/id", None, 1)


def test_users_delete_throws_not_found_error() -> None:
    """Test delete endpoint error response (NotFoundError) with WireMock"""
    test_id = "users.delete.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/users/id", None, 1)


def test_users_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "users.delete.4"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.users.delete(
            id="id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "DELETE", "/api/v2/users/id", None, 1)


def test_users_reset() -> None:
    """Test reset endpoint with WireMock"""
    test_id = "users.reset.0"
    client = get_client(test_id)
    client.users.reset(
        email="email",
    )
    verify_request_count(test_id, "PUT", "/api/v2/users/reset", None, 1)


def test_users_reset_throws_bad_request_error() -> None:
    """Test reset endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.reset.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.reset(
            email="email",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/users/reset", None, 1)


def test_users_reset_throws_internal_server_error() -> None:
    """Test reset endpoint error response (InternalServerError) with WireMock"""
    test_id = "users.reset.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.users.reset(
            email="email",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/api/v2/users/reset", None, 1)


def test_users_me() -> None:
    """Test me endpoint with WireMock"""
    test_id = "users.me.0"
    client = get_client(test_id)
    client.users.me()
    verify_request_count(test_id, "GET", "/api/v2/users/me", None, 1)


def test_users_me_throws_bad_request_error() -> None:
    """Test me endpoint error response (BadRequestError) with WireMock"""
    test_id = "users.me.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.users.me()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/users/me", None, 1)


def test_users_me_throws_internal_server_error() -> None:
    """Test me endpoint error response (InternalServerError) with WireMock"""
    test_id = "users.me.2"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.users.me()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/api/v2/users/me", None, 1)
