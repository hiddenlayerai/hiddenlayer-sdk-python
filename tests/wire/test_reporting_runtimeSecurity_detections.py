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


def test_reporting_runtimeSecurity_detections_by_rule() -> None:
    """Test by_rule endpoint with WireMock"""
    test_id = "reporting.runtime_security.detections.by_rule.0"
    client = get_client(test_id)
    client.reporting.runtime_security.detections.by_rule(
        start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
        end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    )
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/detections/by-rule",
        {"start_timestamp": "2024-01-01T00:00:00Z", "end_timestamp": "2024-01-01T00:00:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_detections_by_rule_throws_bad_request_error() -> None:
    """Test by_rule endpoint error response (BadRequestError) with WireMock"""
    test_id = "reporting.runtime_security.detections.by_rule.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.reporting.runtime_security.detections.by_rule(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/detections/by-rule",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_detections_by_rule_throws_unauthorized_error() -> None:
    """Test by_rule endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reporting.runtime_security.detections.by_rule.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reporting.runtime_security.detections.by_rule(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/detections/by-rule",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_detections_by_rule_throws_forbidden_error() -> None:
    """Test by_rule endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reporting.runtime_security.detections.by_rule.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reporting.runtime_security.detections.by_rule(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/detections/by-rule",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_detections_by_rule_throws_unprocessable_entity_error() -> None:
    """Test by_rule endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reporting.runtime_security.detections.by_rule.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reporting.runtime_security.detections.by_rule(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/detections/by-rule",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_detections_by_rule_throws_internal_server_error() -> None:
    """Test by_rule endpoint error response (InternalServerError) with WireMock"""
    test_id = "reporting.runtime_security.detections.by_rule.5"
    client = get_client(test_id)
    with pytest.raises(InternalServerError) as exc_info:
        client.reporting.runtime_security.detections.by_rule(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/detections/by-rule",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )


def test_reporting_runtimeSecurity_detections_by_rule_throws_service_unavailable_error() -> None:
    """Test by_rule endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "reporting.runtime_security.detections.by_rule.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.reporting.runtime_security.detections.by_rule(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id,
        "GET",
        "/reporting/v2/runtime-security/detections/by-rule",
        {"start_timestamp": "2024-01-15T09:30:00Z"},
        1,
    )
