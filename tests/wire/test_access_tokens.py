import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ForbiddenError,
    InternalServerError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_access_tokens_short_lived() -> None:
    """Test short_lived endpoint with WireMock"""
    test_id = "access.tokens.short_lived.0"
    client = get_client(test_id)
    client.access.tokens.short_lived()
    verify_request_count(test_id, "POST", "/access/v2/tokens/short-lived", None, 1)


def test_access_tokens_short_lived_throws_bad_request_error() -> None:
    """Test short_lived endpoint error response (BadRequestError) with WireMock"""
    test_id = "access.tokens.short_lived.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.access.tokens.short_lived()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/tokens/short-lived", None, 1)


def test_access_tokens_short_lived_throws_unauthorized_error() -> None:
    """Test short_lived endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "access.tokens.short_lived.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.access.tokens.short_lived()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/tokens/short-lived", None, 1)


def test_access_tokens_short_lived_throws_forbidden_error() -> None:
    """Test short_lived endpoint error response (ForbiddenError) with WireMock"""
    test_id = "access.tokens.short_lived.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.access.tokens.short_lived()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/tokens/short-lived", None, 1)


def test_access_tokens_short_lived_throws_unprocessable_entity_error() -> None:
    """Test short_lived endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "access.tokens.short_lived.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.access.tokens.short_lived()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/tokens/short-lived", None, 1)


def test_access_tokens_short_lived_throws_internal_server_error() -> None:
    """Test short_lived endpoint error response (InternalServerError) with WireMock"""
    test_id = "access.tokens.short_lived.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.access.tokens.short_lived()
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/access/v2/tokens/short-lived", None, 1)
