import datetime

import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, ServiceUnavailableError, UnauthorizedError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_metrics_timeseriesConvictions_list_v2() -> None:
    """Test list_v2 endpoint with WireMock"""
    test_id = "metrics.timeseries_convictions.list_v2.0"
    client = get_client(test_id)
    client.metrics.timeseries_convictions.list_v2(
        start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
        end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    )
    verify_request_count(
        test_id,
        "GET",
        "/api/v2/metrics/timeseries-convictions",
        {"start_timestamp": "2024-01-01T00:00:00Z", "end_timestamp": "2024-01-01T00:00:00Z"},
        1,
    )


def test_metrics_timeseriesConvictions_list_v2_throws_bad_request_error() -> None:
    """Test list_v2 endpoint error response (BadRequestError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_v2.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.metrics.timeseries_convictions.list_v2(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/api/v2/metrics/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )


def test_metrics_timeseriesConvictions_list_v2_throws_unauthorized_error() -> None:
    """Test list_v2 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_v2.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.metrics.timeseries_convictions.list_v2(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/api/v2/metrics/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )


def test_metrics_timeseriesConvictions_list_v2_throws_unprocessable_entity_error() -> None:
    """Test list_v2 endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_v2.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.metrics.timeseries_convictions.list_v2(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/api/v2/metrics/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )


def test_metrics_timeseriesConvictions_list_v2_throws_service_unavailable_error() -> None:
    """Test list_v2 endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_v2.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.metrics.timeseries_convictions.list_v2(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/api/v2/metrics/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )


def test_metrics_timeseriesConvictions_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "metrics.timeseries_convictions.list_.0"
    client = get_client(test_id)
    client.metrics.timeseries_convictions.list(
        start_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
        end_timestamp=datetime.datetime.fromisoformat("2024-01-01T00:00:00+00:00"),
    )
    verify_request_count(
        test_id,
        "GET",
        "/metrics/v3/timeseries-convictions",
        {"start_timestamp": "2024-01-01T00:00:00Z", "end_timestamp": "2024-01-01T00:00:00Z"},
        1,
    )


def test_metrics_timeseriesConvictions_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.metrics.timeseries_convictions.list(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/metrics/v3/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )


def test_metrics_timeseriesConvictions_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.metrics.timeseries_convictions.list(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/metrics/v3/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )


def test_metrics_timeseriesConvictions_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.metrics.timeseries_convictions.list(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/metrics/v3/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )


def test_metrics_timeseriesConvictions_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "metrics.timeseries_convictions.list_.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.metrics.timeseries_convictions.list(
            start_timestamp=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(
        test_id, "GET", "/metrics/v3/timeseries-convictions", {"start_timestamp": "2024-01-15T09:30:00Z"}, 1
    )
