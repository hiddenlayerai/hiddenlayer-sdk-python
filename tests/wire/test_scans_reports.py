import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_scans_reports_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "scans.reports.list_.0"
    client = get_client(test_id)
    client.scans.reports.list(
        page_size=5,
        limit=5,
    )
    verify_request_count(test_id, "GET", "/scan/v3/reports", {"page_size": "5", "limit": "5"}, 1)


def test_scans_reports_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.reports.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.reports.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports", None, 1)


def test_scans_reports_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.reports.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.reports.list()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports", None, 1)
