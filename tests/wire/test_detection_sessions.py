import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import ForbiddenError, InternalServerError, NotFoundError, UnauthorizedError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_detection_sessions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "detection.sessions.get.0"
    client = get_client(test_id)
    client.detection.sessions.get(
        session_id="session_id",
    )
    verify_request_count(test_id, "GET", "/detection/v2/sessions/session_id", None, 1)


def test_detection_sessions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "detection.sessions.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.detection.sessions.get(
            session_id="session_id",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/sessions/session_id", None, 1)


def test_detection_sessions_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "detection.sessions.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.detection.sessions.get(
            session_id="session_id",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/sessions/session_id", None, 1)


def test_detection_sessions_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "detection.sessions.get.3"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.detection.sessions.get(
            session_id="session_id",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/sessions/session_id", None, 1)


def test_detection_sessions_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "detection.sessions.get.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.detection.sessions.get(
            session_id="session_id",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/sessions/session_id", None, 1)


def test_detection_sessions_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "detection.sessions.get.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.detection.sessions.get(
            session_id="session_id",
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/detection/v2/sessions/session_id", None, 1)
