import datetime

import pytest
from .conftest import get_client, verify_request_count

from hiddenlayer import BadRequestError, GoneError, NotFoundError, UnprocessableEntityError
from hiddenlayer.core.jsonable_encoder import jsonable_encoder


def test_scans_reports_supplyChain_csv_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "scans.reports.supply_chain.csv.create.0"
    client = get_client(test_id)
    client.scans.reports.supply_chain.csv.create(
        start_time=datetime.datetime.fromisoformat("2025-05-27T00:00:00+00:00"),
        end_time=datetime.datetime.fromisoformat("2025-05-27T23:59:59+00:00"),
        scanner_version="1.0.0",
        detection_category="Embedded Payloads",
        region="us-east-1",
        provider="aws",
    )
    verify_request_count(
        test_id,
        "POST",
        "/scan/v3/reports/supply-chain/csv",
        {
            "start_time": "2025-05-27T00:00:00Z",
            "end_time": "2025-05-27T23:59:59Z",
            "scanner_version": "1.0.0",
            "detection_category": "Embedded Payloads",
            "region": "us-east-1",
            "provider": "aws",
        },
        1,
    )


def test_scans_reports_supplyChain_csv_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.reports.supply_chain.csv.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.scans.reports.supply_chain.csv.create()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/reports/supply-chain/csv", None, 1)


def test_scans_reports_supplyChain_csv_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "scans.reports.supply_chain.csv.create.2"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.scans.reports.supply_chain.csv.create()
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/scan/v3/reports/supply-chain/csv", None, 1)


def test_scans_reports_supplyChain_csv_get() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "scans.reports.supply_chain.csv.get.0"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        for _ in client.scans.reports.supply_chain.csv.get(
            report_id="report_id",
        ):
            pass
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports/supply-chain/csv/report_id", None, 1)


def test_scans_reports_supplyChain_csv_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "scans.reports.supply_chain.csv.get.1"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        for _ in client.scans.reports.supply_chain.csv.get(
            report_id="report_id",
        ):
            pass
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports/supply-chain/csv/report_id", None, 1)


def test_scans_reports_supplyChain_csv_get_throws_gone_error() -> None:
    """Test get endpoint error response (GoneError) with WireMock"""
    test_id = "scans.reports.supply_chain.csv.get.2"
    client = get_client(test_id)
    with pytest.raises(GoneError) as exc_info:
        for _ in client.scans.reports.supply_chain.csv.get(
            report_id="report_id",
        ):
            pass
    assert exc_info.value.status_code == 410
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/scan/v3/reports/supply-chain/csv/report_id", None, 1)
