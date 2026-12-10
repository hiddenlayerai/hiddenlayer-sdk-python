import datetime

import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import (
    BadRequestError,
    ForbiddenError,
    InternalServerError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_reporting_runtimeSecurity_interactions_top_tools() -> None:
    """Test top_tools endpoint with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_tools.0"
    client = get_client(test_id)
    client.reporting.runtime_security.interactions.top_tools(
        start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
        end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    )
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-tools",
        {"start_timestamp": "2024-01-01T00:00:00Z", "end_timestamp": "2024-01-01T00:00:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_tools_throws_bad_request_error() -> None:
    """Test top_tools endpoint error response (BadRequestError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_tools.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.reporting.runtime_security.interactions.top_tools(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-tools",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_tools_throws_unauthorized_error() -> None:
    """Test top_tools endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_tools.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reporting.runtime_security.interactions.top_tools(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-tools",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_tools_throws_forbidden_error() -> None:
    """Test top_tools endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_tools.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reporting.runtime_security.interactions.top_tools(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-tools",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_tools_throws_unprocessable_entity_error() -> None:
    """Test top_tools endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_tools.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reporting.runtime_security.interactions.top_tools(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-tools",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_tools_throws_internal_server_error() -> None:
    """Test top_tools endpoint error response (InternalServerError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_tools.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.reporting.runtime_security.interactions.top_tools(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-tools",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_tools_throws_service_unavailable_error() -> None:
    """Test top_tools endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_tools.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.reporting.runtime_security.interactions.top_tools(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-tools",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_requesters_by_detection() -> None:
    """Test top_requesters_by_detection endpoint with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_requesters_by_detection.0"
    client = get_client(test_id)
    client.reporting.runtime_security.interactions.top_requesters_by_detection(
        start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
        end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    )
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-requesters-by-detection",
        {"start_timestamp": "2024-01-01T00:00:00Z", "end_timestamp": "2024-01-01T00:00:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_requesters_by_detection_throws_bad_request_error() -> None:
    """Test top_requesters_by_detection endpoint error response (BadRequestError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_requesters_by_detection.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.reporting.runtime_security.interactions.top_requesters_by_detection(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-requesters-by-detection",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_requesters_by_detection_throws_unauthorized_error() -> None:
    """Test top_requesters_by_detection endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_requesters_by_detection.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reporting.runtime_security.interactions.top_requesters_by_detection(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-requesters-by-detection",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_requesters_by_detection_throws_forbidden_error() -> None:
    """Test top_requesters_by_detection endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_requesters_by_detection.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reporting.runtime_security.interactions.top_requesters_by_detection(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-requesters-by-detection",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_requesters_by_detection_throws_unprocessable_entity_error() -> None:
    """Test top_requesters_by_detection endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_requesters_by_detection.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reporting.runtime_security.interactions.top_requesters_by_detection(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-requesters-by-detection",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_requesters_by_detection_throws_internal_server_error() -> None:
    """Test top_requesters_by_detection endpoint error response (InternalServerError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_requesters_by_detection.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.reporting.runtime_security.interactions.top_requesters_by_detection(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-requesters-by-detection",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_requesters_by_detection_throws_service_unavailable_error() -> None:
    """Test top_requesters_by_detection endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_requesters_by_detection.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.reporting.runtime_security.interactions.top_requesters_by_detection(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-requesters-by-detection",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_models() -> None:
    """Test top_models endpoint with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_models.0"
    client = get_client(test_id)
    client.reporting.runtime_security.interactions.top_models(
        start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
        end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    )
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-models",
        {"start_timestamp": "2024-01-01T00:00:00Z", "end_timestamp": "2024-01-01T00:00:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_models_throws_bad_request_error() -> None:
    """Test top_models endpoint error response (BadRequestError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_models.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.reporting.runtime_security.interactions.top_models(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-models",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_models_throws_unauthorized_error() -> None:
    """Test top_models endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_models.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reporting.runtime_security.interactions.top_models(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-models",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_models_throws_forbidden_error() -> None:
    """Test top_models endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_models.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reporting.runtime_security.interactions.top_models(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-models",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_models_throws_unprocessable_entity_error() -> None:
    """Test top_models endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_models.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reporting.runtime_security.interactions.top_models(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-models",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_models_throws_internal_server_error() -> None:
    """Test top_models endpoint error response (InternalServerError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_models.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.reporting.runtime_security.interactions.top_models(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-models",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_interactions_top_models_throws_service_unavailable_error() -> None:
    """Test top_models endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "reporting.runtime_security.interactions.top_models.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.reporting.runtime_security.interactions.top_models(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/interactions/top-models",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )
