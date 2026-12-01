import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, GoneError, NotFoundError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_scans_reports_csv_get() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.reports.csv.get.0"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        for _ in client.scans.reports.csv.get(
            report_id="report_id",
        ):
            pass
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports/csv/report_id", None, 1)


def test_scans_reports_csv_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "scans.reports.csv.get.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        for _ in client.scans.reports.csv.get(
            report_id="report_id",
        ):
            pass
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports/csv/report_id", None, 1)


def test_scans_reports_csv_get_throws_gone_error() -> None:
    """Test get endpoint error response (GoneError) with WireMock"""
    test_id = "scans.reports.csv.get.2"
    client = get_client(test_id)
    with pytest.raises(GoneError) as exc_info:
        for _ in client.scans.reports.csv.get(
            report_id="report_id",
        ):
            pass
    assert exc_info.value.status_code == 410
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports/csv/report_id", None, 1)
